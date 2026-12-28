"""Actual capped financing and payout evidence, not a fake execution engine."""
from decimal import Decimal

import pytest
from sqlalchemy import select

from test_four_tier_runtime import dataset, pg_engine, pg_url, session
from app.persistence.models import (
    CashAccount, LedgerEntry, LiquidityBreach, OrganizerObservation,
    OverdraftLiability, OverdraftMovement, PortfolioValuation, SimulationRun, TreasuryDecision,
)
from app.backtesting.runtime import read_hour_receipt
from app.backtesting.service import summarize_receipts
from app.services.hourly_engine import execute_hourly_step
from app.services.run_service import create_simulation_run, get_simulation_snapshot
from app.v1_contracts import CreateRunRequest


@pytest.mark.parametrize("initial,cap,enabled,paid,status", [
    (2_000_000, 100_000, True, 1_000_000, "EXECUTED"),
    (400_000, 100_000, True, 500_000, "PARTIALLY_EXECUTED"),
    (0, 0, False, 0, "FAILED"),
    (400_000, 0, False, 400_000, "PARTIALLY_EXECUTED"),
])
def test_payout_records_only_funded_legs_and_respects_cap(session, initial, cap, enabled, paid, status):
    created = create_simulation_run(session, CreateRunRequest(initial_cash_cents=initial))
    run = session.get(SimulationRun, created.run_id)
    run.policy_json = dict(run.policy_json, strategy="STATIC", allow_overdraft=enabled, max_overdraft_cents=cap)
    row = session.scalar(select(OrganizerObservation).where(
        OrganizerObservation.dataset_id == run.dataset_id,
        OrganizerObservation.timestamp == run.source_start_timestamp))
    # Rollback-only PostgreSQL fixture; immutable source CSV is never edited.
    row.deposits_usd, row.withdrawals_usd = Decimal(0), Decimal(10000)
    session.flush()
    result = execute_hourly_step(session, run.id, 0)
    ledgers = list(session.scalars(select(LedgerEntry).where(LedgerEntry.run_id == run.id, LedgerEntry.step == 1)))
    actual_paid = sum(e.amount_cents for e in ledgers if e.entry_type == "CUSTOMER_WITHDRAWAL_OUTFLOW")
    borrowed = sum(e.amount_cents for e in ledgers if e.entry_type == "OVERDRAFT_DRAW_BORROW")
    assert borrowed <= cap, "Emergency execution exceeded the configured principal cap"
    assert actual_paid == paid
    assert all(e.amount_cents > 0 for e in ledgers)
    decision = session.scalar(select(TreasuryDecision).where(TreasuryDecision.run_id == run.id, TreasuryDecision.step == 1))
    payout = decision.decision_details_json["payout"]
    assert payout["receipt_version"] == "runtime-execution-v1"
    assert payout["status"] == status
    assert payout["requested_amount_cents"] == 1_000_000
    assert payout["executed_amount_cents"] == paid
    assert payout["unpaid_amount_cents"] == 1_000_000-paid
    assert payout["overdraft_draw_cents"] == borrowed
    assert payout["run_id"] == str(run.id) and payout["step"] == 1
    financing_receipts = decision.decision_details_json["financing"]
    movements = list(session.scalars(select(OverdraftMovement).where(OverdraftMovement.run_id == run.id)))
    assert {r["movement_id"] for r in financing_receipts} == {str(m.id) for m in movements}
    assert sum(r["cash_delta_cents"] for r in financing_receipts) == borrowed
    if paid < 1_000_000:
        assert decision.execution_status != "EXECUTED"
        assert decision.decision_details_json["executed"] is False
        assert payout["settlement_status"] == ("UNPAID" if paid == 0 else "PARTIALLY_PAID")
    liabilities = list(session.scalars(select(OverdraftLiability).where(OverdraftLiability.run_id == run.id)))
    assert sum(o.borrowed_cents for o in liabilities) == borrowed
    value = session.scalar(select(PortfolioValuation).where(
        PortfolioValuation.run_id == run.id, PortfolioValuation.reference_id == f"val-{run.id}-1"))
    financing = sum(o.financing_cost_cents or 0 for o in liabilities)
    assert value.liabilities_cents == borrowed + financing
    assert value.net_portfolio_value_cents == initial - paid - financing
    assert result["checking_cents"] >= 0
    if borrowed or paid < 1_000_000:
        assert session.scalar(select(LiquidityBreach.id).where(LiquidityBreach.run_id == run.id))


def test_disabled_overdraft_uses_zero_default_limit():
    from app.services.treasury_adapter import build_four_tier_policy
    policy = build_four_tier_policy({"allow_overdraft": False})
    assert not policy.allow_overdraft and policy.max_overdraft_cents == 0


def test_public_policy_can_configure_borrowing_capacity():
    request = CreateRunRequest.model_validate({"policy": {
        "allow_overdraft": True, "max_overdraft_cents": 12345}})
    assert request.policy.max_overdraft_cents == 12345
    disabled = CreateRunRequest.model_validate({"policy": {"allow_overdraft": False}})
    assert disabled.policy.max_overdraft_cents == 0
    with pytest.raises(ValueError):
        CreateRunRequest.model_validate({"policy": {"allow_overdraft": False, "max_overdraft_cents": 1}})


def test_second_shortfall_cannot_draw_past_existing_principal(session):
    created = create_simulation_run(session, CreateRunRequest(initial_cash_cents=0))
    run = session.get(SimulationRun, created.run_id)
    run.policy_json = dict(run.policy_json, strategy="STATIC", allow_overdraft=True, max_overdraft_cents=100_000)
    rows = list(session.scalars(select(OrganizerObservation).where(
        OrganizerObservation.dataset_id == run.dataset_id,
        OrganizerObservation.timestamp >= run.source_start_timestamp).order_by(OrganizerObservation.timestamp).limit(2)))
    for row in rows:
        row.deposits_usd, row.withdrawals_usd = Decimal(0), Decimal(10000)
    session.flush()
    execute_hourly_step(session, run.id, 0)
    execute_hourly_step(session, run.id, 1)
    debt = list(session.scalars(select(OverdraftLiability).where(OverdraftLiability.run_id == run.id)))
    assert sum(o.outstanding_principal_cents for o in debt) == 100_000
    assert len(debt) == 1
    second = session.scalar(select(TreasuryDecision).where(TreasuryDecision.run_id == run.id, TreasuryDecision.step == 2))
    assert second.decision_details_json["payout"]["executed_amount_cents"] == 0
    assert second.decision_details_json["payout"]["status"] == "FAILED"
    assert second.decision_details_json["payout"]["unpaid_financing_cost_cents"] > 0


def _scripted_run(session, flows, *, initial=0, **policy):
    """A run whose first hours have exactly these (deposits, withdrawals) in rupees."""
    created = create_simulation_run(session, CreateRunRequest(initial_cash_cents=initial))
    run = session.get(SimulationRun, created.run_id)
    run.policy_json = dict(run.policy_json, **{
        "strategy": "STATIC", "allow_overdraft": False, "max_overdraft_cents": 0, **policy})
    rows = list(session.scalars(select(OrganizerObservation).where(
        OrganizerObservation.dataset_id == run.dataset_id,
        OrganizerObservation.timestamp >= run.source_start_timestamp,
    ).order_by(OrganizerObservation.timestamp).limit(len(flows))))
    for row, (deposits, withdrawals) in zip(rows, flows):
        row.deposits_usd, row.withdrawals_usd = Decimal(deposits), Decimal(withdrawals)
    session.flush()
    return run


def _payouts(session, run):
    return [d.decision_details_json["payout"] for d in session.scalars(select(TreasuryDecision).where(
        TreasuryDecision.run_id == run.id).order_by(TreasuryDecision.step))]


def test_unpaid_withdrawals_are_retried_until_paid_and_charged_while_waiting(session):
    # 10,000 requested with no cash; 4,000 arrives, then plenty.
    run = _scripted_run(session, [(0, 10000), (4000, 0), (20000, 1000), (0, 0)])
    for step in range(4):
        result = execute_hourly_step(session, run.id, step)
    first, second, third, fourth = _payouts(session, run)
    assert [p["unpaid_amount_cents"] for p in (first, second, third, fourth)] == [1_000_000, 600_000, 0, 0]
    assert (second["new_request_cents"], second["carried_over_cents"]) == (0, 1_000_000)
    assert second["executed_amount_cents"] == 400_000
    # The late 6,000 and this hour's 1,000 are both paid.
    assert third["executed_amount_cents"] == 700_000 and third["status"] == "EXECUTED"
    assert (fourth["carried_over_cents"], fourth["executed_amount_cents"]) == (0, 0)
    # 1% a day of what is owed, for each hour it stays owed, rounded up to a paisa.
    assert [p["unpaid_charge_cents"] for p in (first, second, third, fourth)] == [417, 250, 0, 0]
    paid = sum(session.scalars(select(LedgerEntry.amount_cents).where(
        LedgerEntry.run_id == run.id, LedgerEntry.entry_type == "CUSTOMER_WITHDRAWAL_OUTFLOW")))
    assert paid == 1_100_000, "Every requested rupee is paid exactly once"

    # The charge lowers the result but never touches cash, NAV or bank liabilities.
    aggregates = result["four_tier"]["aggregates"]
    assert result["checking_cents"] == aggregates["net_portfolio_value_cents"] == 1_300_000
    assert aggregates["total_liabilities_cents"] == 0
    assert aggregates["net_financial_benefit_cents"] == -667
    assert (aggregates["unpaid_outstanding_cents"], aggregates["unpaid_charge_cents"]) == (0, 667)
    snapshot = get_simulation_snapshot(session, run.id).four_tier.aggregates
    assert snapshot.net_financial_benefit_cents == -667 and snapshot.unpaid_charge_cents == 667


def test_report_separates_paid_late_from_still_owed(session):
    run = _scripted_run(session, [(0, 10000), (0, 0), (4000, 500)])
    for step in range(3):
        execute_hourly_step(session, run.id, step)
    receipts = [read_hour_receipt(session, run.id, step) for step in (1, 2, 3)]
    summary = summarize_receipts(receipts[0].opening, receipts)
    assert summary.failed_payouts == 3
    assert summary.unpaid_payouts_cents == 1_050_000, "An amount owed for three hours went unpaid once"
    assert summary.unpaid_outstanding_cents == 650_000
    assert summary.unpaid_charge_cents == 417 + 417 + 271
    assert summary.net_benefit_cents == -summary.unpaid_charge_cents


def test_customers_are_paid_before_a_loan_is_repaid(session):
    run = _scripted_run(session, [(0, 10000), (9000, 0)], allow_overdraft=True, max_overdraft_cents=100_000)
    for step in range(2):
        execute_hourly_step(session, run.id, step)
    assert _payouts(session, run)[1]["unpaid_amount_cents"] == 0
    loans = list(session.scalars(select(OverdraftLiability).where(OverdraftLiability.run_id == run.id)))
    assert sum(loan.outstanding_principal_cents for loan in loans) == 100_000


@pytest.mark.parametrize("strategy", ["STATIC", "REACTIVE", "RESERVE_JUGGLER"])
def test_nothing_is_invested_before_waiting_customers_are_paid(session, strategy):
    # At 17:00 the sweep would otherwise lock up this cash overnight.
    run = _scripted_run(session, [(0, 0)] * 16 + [(0, 1_000_000), (0, 0)], strategy=strategy,
                        base_buffer_cents=0, operational_buffer_cents=0)
    for step in range(17):
        execute_hourly_step(session, run.id, step)
    assert _payouts(session, run)[-1]["unpaid_amount_cents"] == 100_000_000
    cash = session.scalar(select(CashAccount).where(CashAccount.run_id == run.id))
    cash.balance_cents = 100_000_000  # money reaches the account before the sweep
    session.flush()
    execute_hourly_step(session, run.id, 17)
    entries = {e.entry_type: e.amount_cents for e in session.scalars(select(LedgerEntry).where(
        LedgerEntry.run_id == run.id, LedgerEntry.step == 18))}
    assert entries == {"CUSTOMER_WITHDRAWAL_OUTFLOW": 100_000_000}


def test_charge_rate_is_a_policy_setting(session):
    assert CreateRunRequest().policy.unpaid_charge_bps_per_day == 100
    run = _scripted_run(session, [(0, 10000)], unpaid_charge_bps_per_day=240)
    execute_hourly_step(session, run.id, 0)
    assert _payouts(session, run)[0]["unpaid_charge_cents"] == 1000


def test_hours_recorded_before_retries_stay_readable_and_carry_nothing(session):
    run = _scripted_run(session, [(0, 10000), (0, 0)])
    execute_hourly_step(session, run.id, 0)
    decision = session.scalar(select(TreasuryDecision).where(TreasuryDecision.run_id == run.id))
    old = {k: v for k, v in decision.decision_details_json["payout"].items() if k not in {
        "new_request_cents", "carried_over_cents", "unpaid_charge_cents", "unpaid_charge_total_cents"}}
    decision.decision_details_json = {**decision.decision_details_json, "payout": {**old, "automatic_retry": False}}
    session.flush()
    receipt = read_hour_receipt(session, run.id, 1)
    assert receipt.unpaid_payouts_cents == 1_000_000
    assert receipt.closing.unpaid_outstanding_cents == receipt.unpaid_charge_cents == 0
    execute_hourly_step(session, run.id, 1)
    assert _payouts(session, run)[1]["carried_over_cents"] == 0
    assert read_hour_receipt(session, run.id, 2).unpaid_payouts_cents == 0
