"""Size the overnight cash reserve by what a shortfall actually costs.

Every dollar kept out of the repo gives up its yield. Every dollar short has to be
borrowed and, once the overdraft limit is used up, forces the whole repo to be
broken at a penalty. This picks the reserve with the lowest expected total cost,
replaying how far the forecast missed on past nights at the same hour.

Pure calculation: the caller supplies only flows published by the decision time.
"""
from datetime import datetime, timedelta
from decimal import Decimal, ROUND_CEILING
from typing import NamedTuple, Sequence

from .hourly_forecasting import WEEK_HOURS, weekday_mean_flows

CALIBRATION_REFERENCE = "shortfall-priced-v1"

# Judgement calls, not organizer figures. Chosen on January-June source data.
CALIBRATION_NIGHTS = 56
MINIMUM_NIGHTS = 14
# Cost charged per hour in overdraft on top of interest: borrowing is an emergency
# facility, so it is never treated as merely another cheap funding source.
SHORTFALL_HOUR_COST_CENTS = 10_000
# One extra night, this much worse than the worst one seen. Without it, a loss that
# has not happened yet would be priced as impossible.
UNSEEN_NIGHT_SEVERITY = Decimal("0.25")

HISTORY_HOURS = (CALIBRATION_NIGHTS + 2) * 24 + 5 * WEEK_HOURS


class PricedReserve(NamedTuple):
    reserve_cents: int
    coverage: Decimal            # share of replayed nights needing no borrowing
    repo_break_probability: Decimal
    nights: int


def _requirement(flows):
    """Cumulative cash needed by each hour end; deposits net against the same hour."""
    total, path = 0, []
    for deposits, withdrawals in flows:
        total += withdrawals - deposits
        path.append(total)
    return path


def requirement_scenarios(flows: Sequence[tuple[int, int]], first_at: datetime, *, as_of: datetime,
                          horizon_hours: int) -> list[list[int]] | None:
    """Replay past forecast misses onto tonight's forecast; None if history is too short.

    `flows` are contiguous hourly (deposits, withdrawals) cents starting at first_at.
    """
    start = int((as_of - first_at) / timedelta(hours=1))
    lag = start - len(flows)  # publication delay, applied equally to every replayed night
    if lag < 0:
        raise ValueError("calibration cannot use flows at or after the decision time")
    if len(flows) < WEEK_HOURS or lag + horizon_hours > WEEK_HOURS:
        return None
    tonight = _requirement(weekday_mean_flows(flows, start, horizon_hours))
    scenarios = []
    night = start - 24
    while len(scenarios) < CALIBRATION_NIGHTS and night - lag >= WEEK_HOURS:
        if night + horizon_hours <= len(flows):
            forecast = _requirement(weekday_mean_flows(flows[:night - lag], night, horizon_hours))
            actual = _requirement(flows[night:night + horizon_hours])
            scenarios.append([t + a - f for t, a, f in zip(tonight, actual, forecast)])
        night -= 24
    if len(scenarios) < MINIMUM_NIGHTS:
        return None
    worst = max(scenarios, key=max)
    scenarios.append([value + int(abs(value) * UNSEEN_NIGHT_SEVERITY) for value in worst])
    return scenarios


def price_reserve(scenarios: Sequence[Sequence[int]], *, cash_cents: int, floor_cents: int,
                  repo_apy_pct: Decimal, overdraft_apr_pct: Decimal, repo_break_pct: Decimal,
                  overdraft_capacity_cents: int, early_redemption_allowed: bool,
                  holding_hours: int = 15) -> PricedReserve:
    """Lowest expected cost across the reserves that would exactly cover each night."""
    peaks = [max(0, *path) for path in scenarios]
    candidates = sorted({max(floor_cents, peak) for peak in (0, *peaks)})
    # Enough cash to make every candidate affordable, so a poor cash position still
    # reports the reserve that is needed rather than the one it can afford.
    cash = max(cash_cents, candidates[-1])
    hourly_yield = float(repo_apy_pct) / 100 / 8760
    hourly_apr = float(overdraft_apr_pct) / 100 / 8760
    count = len(scenarios)

    def cost(reserve):
        total = 0.0
        for path, peak in zip(scenarios, peaks):
            if peak <= reserve:
                continue
            for need in path:
                if need > reserve:
                    total += min(need - reserve, overdraft_capacity_cents) * hourly_apr + SHORTFALL_HOUR_COST_CENTS
            beyond = peak - reserve - overdraft_capacity_cents
            if beyond > 0:
                # Positions are broken whole. If they cannot be broken, customers go unpaid.
                total += (float(repo_break_pct) / 100 * (cash - reserve)
                          if early_redemption_allowed else beyond)
        return reserve * hourly_yield * holding_hours + total / count

    reserve = min(candidates, key=lambda value: (cost(value), value))
    covered = sum(peak <= reserve for peak in peaks)
    broken = (sum(peak - reserve > overdraft_capacity_cents for peak in peaks)
              if early_redemption_allowed else 0)
    share = lambda hits: (Decimal(hits) / count).quantize(Decimal("0.0001"), rounding=ROUND_CEILING)
    return PricedReserve(reserve, max(Decimal("0.0001"), share(covered)), share(broken), count - 1)
