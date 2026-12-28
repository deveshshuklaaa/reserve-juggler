from datetime import datetime, timedelta
from decimal import Decimal
from types import SimpleNamespace

import pytest

from treasury_intelligence.hourly_forecasting import forecast_hourly_cashflows, weekday_mean_flows
from treasury_intelligence.shortfall_pricing import price_reserve, requirement_scenarios

MONDAY = datetime(2026, 1, 5)
M = 100_000_000  # $1M in cents


def flows(hours, weekend=0):
    """$1M a day drains at 18:00, plus `weekend` on Saturdays and Sundays."""
    rows = []
    for hour in range(hours):
        at = MONDAY + timedelta(hours=hour)
        drain = (M + (weekend if at.weekday() >= 5 else 0)) if at.hour == 18 else 0
        rows.append((0, drain))
    return rows


def price(scenarios, **changes):
    return price_reserve(scenarios, **(dict(cash_cents=60 * M, floor_cents=0, repo_apy_pct=Decimal("4.3"),
        overdraft_apr_pct=Decimal("12"), repo_break_pct=Decimal("0.5"), overdraft_capacity_cents=50 * M,
        early_redemption_allowed=True) | changes))


# 99 ordinary nights short $5M all night, and one short $30M for a single hour.
MIXED = [[5 * M] * 15] * 99 + [[30 * M] + [5 * M] * 14]


def test_rare_shortfall_is_borrowed_when_overdraft_can_absorb_it():
    result = price(MIXED)
    assert result.reserve_cents == 5 * M
    assert result.coverage == Decimal("0.99") and result.repo_break_probability == 0


def test_same_shortfall_is_reserved_for_when_borrowing_is_expensive_or_likely():
    likely = [[5 * M]] * 50 + [[30 * M] * 15] * 50
    assert price(likely).reserve_cents == 30 * M


def test_break_risk_is_weighed_against_yield_when_overdraft_is_off():
    # 0.5% of the repo lost 2% of the time costs more than one night of 4.3% yield...
    often = [[5 * M]] * 98 + [[30 * M]] * 2
    assert price(often, overdraft_capacity_cents=0).reserve_cents == 30 * M
    # ...but 0.1% of the time it does not, and the risk is reported rather than hidden.
    rarely = [[5 * M]] * 999 + [[30 * M]]
    result = price(rarely, overdraft_capacity_cents=0)
    assert result.reserve_cents == 5 * M and result.repo_break_probability == Decimal("0.001")


def test_unpayable_customers_are_never_traded_for_yield():
    rarely = [[5 * M]] * 999 + [[30 * M]]
    assert price(rarely, overdraft_capacity_cents=0, early_redemption_allowed=False).reserve_cents == 30 * M


def test_reserve_respects_floor_and_does_not_hide_a_cash_shortage():
    assert price(MIXED, floor_cents=7 * M).reserve_cents == 7 * M
    assert price(MIXED, cash_cents=0).reserve_cents == 5 * M


def test_scenarios_add_an_unseen_worse_night_and_need_enough_history():
    as_of = MONDAY + timedelta(days=60, hours=17)
    history = flows(60 * 24 + 17)
    scenarios = requirement_scenarios(history, MONDAY, as_of=as_of, horizon_hours=15)
    assert max(scenarios[0]) == M
    assert max(scenarios[-1]) == M * 5 // 4 > max(max(path) for path in scenarios[:-1])
    short = MONDAY + timedelta(days=20, hours=17)
    assert requirement_scenarios(flows(20 * 24 + 17), MONDAY, as_of=short, horizon_hours=15) is None


@pytest.mark.parametrize("delay", [0, 1, 5])
def test_scenarios_accept_publication_delay_but_never_future_flows(delay):
    as_of = MONDAY + timedelta(days=60, hours=17)
    published = flows(60 * 24 + 17 - delay)
    assert requirement_scenarios(published, MONDAY, as_of=as_of, horizon_hours=15) is not None
    with pytest.raises(ValueError, match="decision time"):
        requirement_scenarios(flows(60 * 24 + 18), MONDAY, as_of=as_of, horizon_hours=15)


def test_replayed_nights_use_only_what_was_published_then():
    history = [(0, hour) for hour in range(40 * 24)]
    start = 30 * 24
    assert weekday_mean_flows(history[:start], start, 5) == weekday_mean_flows(history, start, 5)


def test_weekday_forecast_sees_the_weekend_that_yesterday_cannot():
    history = [SimpleNamespace(timestamp=MONDAY + timedelta(hours=i), deposits_cents=d, withdrawals_cents=w)
               for i, (d, w) in enumerate(flows(33 * 24, weekend=20 * M))]
    saturday = MONDAY + timedelta(days=33)
    def at_18(model):
        result = forecast_hourly_cashflows(history, as_of=saturday, start_at=saturday, horizon_hours=24, model_version=model)
        return result, result.points[18].predicted_withdrawals_cents
    assert at_18("hourly-seasonal-naive-v1")[1] == M
    result, drain = at_18("hourly-weekday-mean-v1")
    assert drain == 21 * M and result.model_version == "hourly-weekday-mean-v1"
    young = forecast_hourly_cashflows(history[:48], as_of=MONDAY + timedelta(days=2), horizon_hours=15,
                                      model_version="hourly-weekday-mean-v1")
    assert "fallback" in young.model_version
