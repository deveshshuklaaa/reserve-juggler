"""Stress events must use their settings, end on time and never lose customer money."""
import pytest
from sqlalchemy import select

from test_four_tier_runtime import dataset, pg_engine, pg_url, session
from app.persistence.models import LedgerEntry, SimulationRun
from app.services.run_service import (
    advance_simulation_run, apply_simulation_scenario, create_simulation_run,
    get_simulation_snapshot, update_simulation_policy,
)
from app.v1_contracts import AdvanceRequest, CreateRunRequest, PolicyPatch, ScenarioRequest


def new_run(session, **kwargs):
    # Enough cash to pay everyone, so every request shows up as one payment.
    return create_simulation_run(session, CreateRunRequest(
        initial_cash_cents=100_000_000_000, duration_steps=48, **kwargs)).run_id


def flows(session, run_id, steps):
    current = session.get(SimulationRun, run_id).current_step
    advance_simulation_run(session, run_id, AdvanceRequest(expected_step=current, steps=steps - current))
    totals = {step: [0, 0] for step in range(1, steps + 1)}
    for entry in session.scalars(select(LedgerEntry).where(LedgerEntry.run_id == run_id)):
        if entry.entry_type in ("CUSTOMER_DEPOSIT_INFLOW", "CUSTOMER_WITHDRAWAL_OUTFLOW"):
            totals[entry.step][entry.entry_type == "CUSTOMER_WITHDRAWAL_OUTFLOW"] += entry.amount_cents
    return totals


def stress(session, run_id, scenario, step, **parameters):
    apply_simulation_scenario(session, run_id, ScenarioRequest(
        scenario=scenario, effective_step=step, parameters=parameters))


def statuses(session, run_id):
    return [event.status for event in get_simulation_snapshot(session, run_id).scenarios]


def test_each_event_uses_its_settings_and_ends(session):
    normal = flows(session, new_run(session), 6)
    spike, drop, shock = new_run(session), new_run(session), new_run(session)
    stress(session, spike, "HIGH_WITHDRAWAL", 2, duration_steps=2, multiplier_bps=30000)
    stress(session, drop, "LOW_DEPOSIT", 2, duration_steps=2, reduction_bps=6000)
    stress(session, shock, "LIQUIDITY_SHOCK", 2, duration_steps=8, shock_cents=123)
    assert statuses(session, spike) == ["SCHEDULED"]
    spiked, dropped, shocked = (flows(session, run, 6) for run in (spike, drop, shock))
    for step, (deposit, withdrawal) in normal.items():
        assert spiked[step] == [deposit, withdrawal * (3 if step in (2, 3) else 1)]
        assert dropped[step] == [deposit - (deposit * 6000 // 10000 if step in (2, 3) else 0), withdrawal]
        assert shocked[step] == [deposit, withdrawal + (123 if step == 2 else 0)]
    assert statuses(session, spike) == statuses(session, shock) == ["COMPLETED"]


def test_delayed_deposits_arrive_later_and_none_are_lost(session):
    normal = flows(session, new_run(session), 8)
    run = new_run(session)
    stress(session, run, "SETTLEMENT_DELAY", 2, duration_steps=2, delay_steps=3, fraction_bps=7500)
    delayed = flows(session, run, 8)
    held = {step: normal[step][0] * 7500 // 10000 for step in (2, 3)}
    for step in range(1, 9):
        assert delayed[step][0] == normal[step][0] - held.get(step, 0) + held.get(step - 3, 0)
    assert sum(d for d, _ in delayed.values()) == sum(d for d, _ in normal.values())


def test_the_event_that_starts_last_wins_whatever_order_they_were_submitted_in(session):
    normal = flows(session, new_run(session), 6)
    run = new_run(session)
    stress(session, run, "HIGH_WITHDRAWAL", 4, duration_steps=1, multiplier_bps=20000)
    stress(session, run, "HIGH_WITHDRAWAL", 2, duration_steps=5, multiplier_bps=50000)
    result = flows(session, run, 6)
    assert [result[s][1] / normal[s][1] for s in range(1, 7)] == [1, 5, 5, 2, 1, 1]
    assert statuses(session, run) == ["COMPLETED", "SUPERSEDED"]


@pytest.mark.parametrize("step", [0, 49])
def test_events_cannot_start_in_the_past_or_after_the_run(session, step):
    with pytest.raises(ValueError, match="must start after step 0 and no later than step 48"):
        stress(session, new_run(session), "HIGH_WITHDRAWAL", step)


@pytest.mark.parametrize("parameters", [
    {"multiplier": -1}, {"multiplier": "NaN"}, {"multiplier": "many"}, {"multiplier_bps": 9999},
    {"reduction_bps": 10001}, {"fraction_bps": -1}, {"delay_steps": 0}, {"duration_steps": 1.5},
    {"duration_steps": True}, {"shock_cents": 0}, {"amount_cents": "5"},
])
def test_impossible_settings_are_rejected(parameters):
    with pytest.raises(ValueError):
        ScenarioRequest(scenario="HIGH_WITHDRAWAL", parameters=parameters)


def test_policy_settings_offered_in_the_app_change_the_run(session):
    def after_sweep(**patch):
        run_id = new_run(session, start_time="2026-01-01T00:00:00Z")
        if patch:
            update_simulation_policy(session, run_id, PolicyPatch(**patch))
        return advance_simulation_run(session, run_id, AdvanceRequest(expected_step=0, steps=18))

    usual = after_sweep()
    assert usual.vault_locked_cents > 0
    bigger = after_sweep(operational_buffer_cents=1_050_000_000)
    assert bigger.required_reserve_cents >= usual.required_reserve_cents + 1_000_000_000
    assert after_sweep(minimum_sweep_cents=200_000_000_000).vault_locked_cents == 0
    assert not after_sweep(early_redemption_allowed=False).four_tier.tier1.early_redemption_allowed
