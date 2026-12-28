"""Stress scenarios: which event is running, when it ends, and what it does to cash flows.

Every step is one hour. The event that started last is the one running, and flows are
normal again once it ends. An event without a duration runs until another one starts.
"""

from datetime import timedelta
from decimal import Decimal
from typing import Any, Callable, NamedTuple

DEFAULT_DELAY_STEPS = 8


class StressedFlows(NamedTuple):
    inflow_cents: int
    new_outflow_cents: int


def _events(run) -> list[dict[str, Any]]:
    base = {"scenario": run.scenario or "NORMAL", "effective_step": 1, "parameters": {}}
    return [base, *(run.policy_json or {}).get("scenarios", [])]


def _start(event: dict[str, Any]) -> int:
    return event.get("effective_step", 1)


def _end(event: dict[str, Any]) -> int | None:
    """First step after the event, or None when it has no set duration."""
    if event["scenario"] == "LIQUIDITY_SHOCK":  # one payment, not one every hour
        return _start(event) + 1
    duration = (event.get("parameters") or {}).get("duration_steps")
    return None if duration is None else _start(event) + duration


def running_event(run, step: int) -> dict[str, Any] | None:
    """The event that changes this step's cash flows, if any."""
    started = [event for event in _events(run) if _start(event) <= step]
    if not started:
        return None
    event = sorted(started, key=_start)[-1]  # stable sort: on a tie, the one submitted last
    end = _end(event)
    return None if event["scenario"] == "NORMAL" or (end is not None and step >= end) else event


def scenario_history(run) -> list[dict[str, Any]]:
    """Submitted events in order, each with its status at the run's current step."""
    events = (run.policy_json or {}).get("scenarios", [])
    order = sorted(range(len(events)), key=lambda index: (_start(events[index]), index))
    history = [None] * len(events)
    for position, index in enumerate(order):
        event = events[index]
        end = _end(event)
        replaced = _start(events[order[position + 1]]) if position + 1 < len(order) else run.current_step + 1
        if _start(event) > run.current_step:
            status = "SCHEDULED"
        elif end is not None and end <= min(run.current_step, replaced):
            status = "COMPLETED"
        else:
            status = "SUPERSEDED" if replaced <= run.current_step else "ACTIVE"
        history[index] = {"id": f"EV-{index + 1}", "scenario": event["scenario"], "effective_step": _start(event),
                          "status": status, "parameters": event.get("parameters") or {}}
    return history


def _held_back(event: dict[str, Any], deposits_cents: int) -> int:
    return deposits_cents * (event.get("parameters") or {}).get("fraction_bps", 10000) // 10000


def _delay(event: dict[str, Any]) -> int:
    return (event.get("parameters") or {}).get("delay_steps", DEFAULT_DELAY_STEPS)


def apply_scenario(run, step: int, deposits_cents: int, withdrawals_cents: int,
                   deposits_at: Callable[[int], int]) -> StressedFlows:
    """Cash flows for one step after stress. `deposits_at` returns an earlier step's deposits."""
    inflow, outflow = deposits_cents, withdrawals_cents
    event = running_event(run, step)
    parameters = (event or {}).get("parameters") or {}
    kind = event["scenario"] if event else "NORMAL"
    if kind == "HIGH_WITHDRAWAL":
        outflow = int(withdrawals_cents * _multiplier(parameters, "multiplier_bps", "1.5"))
    elif kind == "LOW_DEPOSIT":
        if "reduction_bps" in parameters:
            inflow = deposits_cents - deposits_cents * parameters["reduction_bps"] // 10000
        else:
            inflow = int(deposits_cents * _multiplier(parameters, None, "0.5"))
    elif kind == "SETTLEMENT_DELAY":
        inflow -= _held_back(event, deposits_cents)
    elif kind == "LIQUIDITY_SHOCK":
        outflow += int(parameters.get("amount_cents", parameters.get("shock_cents", 500000000)))

    # Deposits held back earlier arrive now, even if that event has since ended.
    for delay in {_delay(e) for e in _events(run) if e["scenario"] == "SETTLEMENT_DELAY"}:
        earlier = running_event(run, step - delay) if step > delay else None
        if earlier and earlier["scenario"] == "SETTLEMENT_DELAY" and _delay(earlier) == delay:
            inflow += _held_back(earlier, deposits_at(step - delay))
    return StressedFlows(inflow, outflow)


def is_stressed(run) -> bool:
    return any(event["scenario"] != "NORMAL" for event in _events(run))


def experienced_flows(run, rows: list, start: int = 0) -> list:
    """What customers of this run really did, for the hourly source rows from index `start` on.

    Rows from before the run began are unchanged. Pass only rows that are already
    published: this reports past stress and must never reveal a scheduled event.
    """
    first_step = 1 + (rows[0].timestamp - run.source_start_timestamp) // timedelta(hours=1) if rows else 1
    cents = lambda amount: int(round(amount * 100))
    result = []
    for index in range(start, len(rows)):
        row, step = rows[index], first_step + index
        if step >= 1:
            flows = apply_scenario(run, step, cents(row.deposits_usd), cents(row.withdrawals_usd),
                                   lambda earlier: cents(rows[earlier - first_step].deposits_usd))
            deposits, withdrawals = Decimal(flows.inflow_cents) / 100, Decimal(flows.new_outflow_cents) / 100
            row = row._replace(deposits_usd=deposits, withdrawals_usd=withdrawals,
                net_flow_usd=row.net_flow_usd + (deposits - row.deposits_usd) - (withdrawals - row.withdrawals_usd))
        result.append(row)
    return result


def _multiplier(parameters: dict[str, Any], bps_name: str | None, default: str) -> Decimal:
    if bps_name and bps_name in parameters:
        return Decimal(parameters[bps_name]) / 10000
    return Decimal(str(parameters.get("multiplier", default)))
