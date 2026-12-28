"""The priced reserve and the never-invest baseline through the real engine."""
from datetime import datetime, timedelta
from decimal import Decimal

import pytest
from sqlalchemy import select

from app.backtesting.runtime import SharedRuntimeFactory
from app.backtesting.service import BacktestService
from app.persistence.models import InvestmentMovement, OrganizerObservation, SimulationRun, TreasuryDecision
from app.services.hourly_engine import execute_hourly_step
from app.services.run_service import create_simulation_run
from app.services.treasury_adapter import get_hourly_forecasts_from_db
from app.v1_contracts import CreateRunRequest
from .test_runtime_persistence import runtime_database, runtime_session

AT = datetime(2026, 5, 5, 17)


def sweep(session, strategy, start=AT, steps=1):
    created = create_simulation_run(session, CreateRunRequest(initial_cash_cents=6_000_000_000, duration_steps=20),
                                    source_start_timestamp=start)
    run = session.get(SimulationRun, created.run_id)
    for step in range(steps):
        execute_hourly_step(session, run.id, step, strategy=strategy)
    decision = session.scalar(select(TreasuryDecision).where(
        TreasuryDecision.run_id == run.id, TreasuryDecision.step == 1))
    invested = sum(session.scalars(select(InvestmentMovement.principal_cents).where(
        InvestmentMovement.run_id == run.id, InvestmentMovement.kind == "INVESTMENT")))
    return run, decision, invested


def test_juggler_prices_its_reserve_and_never_plans_to_borrow(runtime_session):
    run, decision, invested = sweep(runtime_session, "RESERVE_JUGGLER")
    assert decision.decision_details_json["availability"]["calibration"] == "shortfall-priced-v1"
    need = peak = 0
    for point in get_hourly_forecasts_from_db(runtime_session, run.dataset_id, AT, horizon_hours=15):
        need += point.predicted_withdrawals_cents - point.predicted_deposits_cents
        peak = max(peak, need)
    assert decision.required_reserve_cents >= peak + 50_000_000
    assert invested == run.initial_cash_cents - decision.required_reserve_cents > 0


def test_priced_reserve_ignores_flows_not_yet_published(runtime_session):
    _, before, _ = sweep(runtime_session, "RESERVE_JUGGLER")
    for row in runtime_session.scalars(select(OrganizerObservation).where(
            OrganizerObservation.timestamp >= AT, OrganizerObservation.timestamp < AT + timedelta(days=2))):
        row.withdrawals_usd = Decimal("99999999.99")
    runtime_session.flush()
    _, after, _ = sweep(runtime_session, "RESERVE_JUGGLER")
    assert after.required_reserve_cents == before.required_reserve_cents


def test_juggler_falls_back_until_there_is_enough_history(runtime_session):
    _, decision, _ = sweep(runtime_session, "RESERVE_JUGGLER", start=datetime(2026, 1, 1, 17))
    assert decision.decision_details_json["availability"]["calibration"] == "fallback-baseline-v1"


def test_all_cash_never_invests(runtime_session):
    _, decision, invested = sweep(runtime_session, "ALL_CASH", steps=16)
    assert invested == 0 and decision.action != "SWEEP"


def test_failed_evaluation_without_hourly_savepoints_leaves_nothing_behind(runtime_session, request_spec, monkeypatch):
    """The comparison endpoint relies on its outer savepoint, not one per hour."""
    import app.backtesting.runtime as runtime
    from sqlalchemy import func, select
    from app.persistence.models import LedgerEntry, SimulationRun

    def counts():
        return [runtime_session.scalar(select(func.count()).select_from(model)) for model in (SimulationRun, LedgerEntry)]

    before, read, hours = counts(), runtime.read_hour_receipt, []

    def fail_on_third_hour(*args):
        hours.append(args)
        if len(hours) == 3:
            raise runtime.EngineContractError("injected")
        return read(*args)

    monkeypatch.setattr(runtime, "read_hour_receipt", fail_on_third_hour)
    factory = SharedRuntimeFactory(session=runtime_session, hourly_savepoints=False)
    with pytest.raises(runtime.EngineContractError, match="injected"):
        with runtime_session.begin_nested():
            BacktestService(factory).compare(request_spec.model_copy(update={"policy_json": "{}"}))
    assert counts() == before
