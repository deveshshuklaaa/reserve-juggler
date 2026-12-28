import { DEFAULT_RUN, LIVE_OVERDRAFT_LIMIT, OVERDRAFT_LIMIT } from '../mocks/constants';
import { rupeesToPaise } from './format';

// ₹10,000 crore. Keeps every sum of balances well inside exact JavaScript integers.
export const MAX_FUNDING_CENTS = 10_000_000_000_000;
const LAKH = 10_000_000;

export function defaultFunding(mode) {
  return { initial_cash_cents: DEFAULT_RUN.initial_checking_cents,
    max_overdraft_cents: mode === 'real' ? LIVE_OVERDRAFT_LIMIT : OVERDRAFT_LIMIT };
}

export function fundingText(funding) {
  return { cash: String(funding.initial_cash_cents / 100), overdraft: String(funding.max_overdraft_cents / 100) };
}

export function parseRupees(value, label) {
  let paise;
  try { paise = rupeesToPaise(String(value).trim().replaceAll(',', '')); }
  catch { throw new Error(`${label}: enter an amount in rupees, with at most two decimal places.`); }
  if (paise > MAX_FUNDING_CENTS) throw new Error(`${label}: enter ₹10,000 crore or less.`);
  return paise;
}

export function parseFunding(text) {
  return { initial_cash_cents: parseRupees(text.cash, 'Opening cash'),
    max_overdraft_cents: parseRupees(text.overdraft, 'Overdraft limit') };
}

// The opening cash that closes a shortfall, rounded up to a whole lakh.
export function suggestedCash(openingCents, extraCents) {
  return Math.min(MAX_FUNDING_CENTS, Math.ceil((openingCents + extraCents) / LAKH) * LAKH);
}
