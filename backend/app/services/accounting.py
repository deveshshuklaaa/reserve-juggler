"""Shared execution accounting conventions; no strategy or forecasting logic."""
from datetime import timedelta
from decimal import Decimal, ROUND_HALF_UP, localcontext

from sqlalchemy import func, or_, select
from app.persistence.models import BondPosition, EquityPosition, InvestmentMovement, LedgerEntry, OrganizerObservation, OverdraftLiability, OverdraftMovement, RepoPosition
from treasury_intelligence.instrument_economics import usd_to_ledger_cents


def financial_performance(session, run, net_asset_value_cents):
    """Read-only aggregate of actual books; borrowed principal is never income."""
    # PostgreSQL SUM keeps integer-cent arithmetic exact and avoids reloading
    # every historical ledger object on every simulated hour.
    repo_income = int(session.scalar(select(func.coalesce(func.sum(RepoPosition.realized_interest_cents), 0)).where(
        RepoPosition.run_id == run.id)))
    realized_market = sum(int(session.scalar(select(func.coalesce(func.sum(model.realized_pnl_cents), 0)).where(
        model.run_id == run.id))) for model in (BondPosition, EquityPosition))
    customer_delta = int(session.scalar(select(func.coalesce(func.sum(
        LedgerEntry.balance_after_cents - LedgerEntry.balance_before_cents), 0)).where(
            LedgerEntry.run_id == run.id,
            LedgerEntry.entry_type.in_(["CUSTOMER_DEPOSIT_INFLOW", "CUSTOMER_WITHDRAWAL_OUTFLOW"]))))
    return repo_income+realized_market, net_asset_value_cents-run.initial_cash_cents-customer_delta


def unpaid_withdrawals(decision):
    """(still owed to customers, total charged for it so far) after a decision's hour.

    Hours recorded before retries existed dropped what they could not pay, so
    nothing carries over from them.
    """
    payout = ((decision.decision_details_json or {}).get("payout") or {}) if decision is not None else {}
    if not payout.get("automatic_retry"):
        return 0, 0
    return payout["unpaid_amount_cents"], payout["unpaid_charge_total_cents"]


def unpaid_charge_cents(owed_cents, bps_per_day):
    """One hour's charge on money customers are still waiting for, rounded up."""
    return -(-owed_cents * bps_per_day // 240000)


def aggregate_acquisition_price(positions):
    """A mixed-lot portfolio has no single acquisition index; never invent one."""
    prices = {p.acquisition_price_index for p in positions if p.status == "OPEN"}
    return str(next(iter(prices))) if len(prices) == 1 else None


def market_cost_basis(session, position):
    """Remaining actual acquisition cents, not a repricing of the original lot.

    Execution movements release basis on each sale. Legacy opening positions
    without movements retain their persisted value-minus-unrealized basis.
    """
    link = (InvestmentMovement.bond_position_id if isinstance(position, BondPosition)
            else InvestmentMovement.equity_position_id)
    rows = list(session.scalars(select(InvestmentMovement).where(
        InvestmentMovement.run_id == position.run_id, link == position.id,
        InvestmentMovement.kind.in_(["INVESTMENT", "LIQUIDATION"]))))
    buys = [m for m in rows if m.kind == "INVESTMENT"]
    if buys:
        basis = sum(m.principal_cents or 0 for m in buys) - sum(
            m.principal_cents or 0 for m in rows if m.kind == "LIQUIDATION")
    elif position.current_market_value_cents is not None and position.unrealized_pnl_cents is not None:
        basis = position.current_market_value_cents - position.unrealized_pnl_cents
    else:
        with localcontext() as context:
            context.prec = 80
            basis = usd_to_ledger_cents(position.quantity * position.acquisition_price_index)
    if basis < 0:
        raise ValueError("Market movements release more basis than was acquired")
    return basis


def repo_hourly_rates(session, position, as_of, publication_delay_seconds=0):
    """Freeze each earning hour's rate at that hour's close, not at later replay.

    Simulation convention confirmed by the project owner. It is not a claim
    about the organizer's actual publication behavior or real repo contracts.
    """
    from bisect import bisect_right
    if type(publication_delay_seconds) is not int or not 0 <= publication_delay_seconds <= 2147483647:
        raise ValueError("Publication delay must be nonnegative integer seconds within int32")
    end = min(as_of, position.scheduled_maturity_at)
    seconds = (end-position.entered_at).total_seconds()
    if seconds < 0 or seconds % 3600:
        raise ValueError("Repo accrual requires complete native earning hours")
    count = int(seconds // 3600)
    if not count:
        return []
    last_cutoff = end-timedelta(hours=1, seconds=publication_delay_seconds)
    rows = list(session.scalars(select(OrganizerObservation).where(
        OrganizerObservation.dataset_id == position.dataset_id,
        OrganizerObservation.timestamp <= last_cutoff
    ).order_by(OrganizerObservation.timestamp.desc()).limit(count+2)))
    rows.reverse()
    timestamps = [row.timestamp for row in rows]
    result = []
    for hour in range(count):
        earned_at = position.entered_at+timedelta(hours=hour)
        close = earned_at+timedelta(hours=1)
        cutoff = earned_at-timedelta(seconds=publication_delay_seconds)
        index = bisect_right(timestamps, cutoff)-1
        if index < 0:
            raise ValueError("Repo accrual has no eligible published rate")
        row = rows[index]
        if not publication_delay_seconds and row.timestamp != earned_at:
            raise ValueError("Repo accrual requires complete, contiguous earned source hours")
        result.append(dict(earned_at=earned_at.isoformat(), accrual_cutoff=close.isoformat(),
            rate_observed_at=row.timestamp.isoformat(),
            rate_available_at=(row.timestamp+timedelta(hours=1, seconds=publication_delay_seconds)).isoformat(),
            apy_pct=str(row.tier1_repo_rate_apy)))
    return result


def repo_interest_cents(session, position, as_of, publication_delay_seconds=0):
    """ACT/365 simple floating interest: accumulate exact selected APYs, round once."""
    rates = repo_hourly_rates(session, position, as_of, publication_delay_seconds)
    with localcontext() as context:
        context.prec = 80
        interest = Decimal(position.principal_cents) * sum(
            (Decimal(row["apy_pct"]) for row in rates), Decimal(0)) / Decimal(876000)
        return int(interest.to_integral_value(rounding=ROUND_HALF_UP))


def rupees(paise):
    """Money for people: 2000000000 paise -> ₹2,00,00,000.00 (Indian grouping)."""
    whole, fraction = divmod(abs(int(paise)), 100)
    head, tail = str(whole)[:-3], str(whole)[-3:]
    groups = []
    while head:
        groups.insert(0, head[-2:])
        head = head[:-2]
    return f"{'-' if paise < 0 else ''}₹{','.join([*groups, tail])}.{fraction:02d}"


def open_overdrafts(session, run_id):
    """Loans still owing principal or interest, oldest first, with interest paid so far.

    Settled loans are skipped in SQL: a long run accumulates hundreds of them.
    """
    paid = select(
        OverdraftMovement.liability_id,
        func.sum(OverdraftMovement.financing_cost_cents).label("cents"),
    ).where(
        OverdraftMovement.run_id == run_id, OverdraftMovement.kind == "REPAYMENT",
    ).group_by(OverdraftMovement.liability_id).subquery()
    paid_cents = func.coalesce(paid.c.cents, 0)
    rows = session.execute(select(OverdraftLiability, paid_cents).outerjoin(
        paid, paid.c.liability_id == OverdraftLiability.id).where(
        OverdraftLiability.run_id == run_id,
        or_(OverdraftLiability.outstanding_principal_cents > 0,
            func.coalesce(OverdraftLiability.financing_cost_cents, 0) > paid_cents),
    ).order_by(OverdraftLiability.borrowed_at, OverdraftLiability.id)).all()
    return [loan for loan, _ in rows], {loan.id: int(cents) for loan, cents in rows}
