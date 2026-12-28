import { render, screen, within } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { afterEach, describe, expect, it, vi } from 'vitest';
import { AppRoutes } from '../src/App';
import { createMockApi } from '../src/api/mockTreasuryApi';
import { createRealApi } from '../src/api/treasuryApi';
import { SimulationProvider } from '../src/context/SimulationContext';
import { backtest } from '../src/mocks/mockEngine';
import { MAX_FUNDING_CENTS, parseFunding, suggestedCash } from '../src/utils/funding';

vi.mock('../src/components/Charts', () => ({ TimeChart: () => <div />, ComparisonBars: () => <div /> }));
afterEach(() => vi.unstubAllGlobals());
function mount(api, path = '/command-center') {
  render(<MemoryRouter initialEntries={[path]}><SimulationProvider api={api}><AppRoutes /></SimulationProvider></MemoryRouter>);
  return userEvent.setup();
}
async function fill(user, label, value) {
  const input = screen.getByLabelText(label, { exact: false });
  await user.clear(input); if (value) await user.type(input, value);
}
const bodies = (fetch) => fetch.mock.calls.map(([, init]) => init.body && JSON.parse(init.body));

describe('funding amounts', () => {
  it('reads rupees, with or without Indian commas, and accepts a zero overdraft', () => {
    expect(parseFunding({ cash: '3,50,00,000.25', overdraft: '0' })).toEqual({ initial_cash_cents: 3500000025, max_overdraft_cents: 0 });
  });
  it.each([['', '0', /Opening cash/], ['-5', '0', /Opening cash/], ['1', '', /Overdraft limit/], ['1.234', '0', /two decimal/], ['100000000001', '0', /₹10,000 crore/]])('rejects %s and %s', (cash, overdraft, message) => {
    expect(() => parseFunding({ cash, overdraft })).toThrow(message);
  });
  it('rounds the suggested cash up to a whole lakh, within the limit', () => {
    expect(suggestedCash(2000000000, 901291537)).toBe(2910000000);
    expect(suggestedCash(MAX_FUNDING_CENTS, 1)).toBe(MAX_FUNDING_CENTS);
  });
});

describe('live requests', () => {
  const live = (...replies) => {
    const fetch = vi.fn(); for (const reply of replies) fetch.mockResolvedValueOnce(new Response(JSON.stringify(reply)));
    vi.stubGlobal('fetch', fetch); return fetch;
  };
  it('sends the chosen funding with a created run', async () => {
    const fetch = live({ run_id: 'r' });
    await createRealApi().createRun({ initial_checking_cents: 1, initial_cash_cents: 3000000000, max_overdraft_cents: 700000000 });
    expect(bodies(fetch)[0]).toMatchObject({ initial_cash_cents: 3000000000, policy: { allow_overdraft: true, max_overdraft_cents: 700000000 } });
  });
  it('turns the overdraft off when the limit is zero', async () => {
    const fetch = live({ run_id: 'r' });
    await createRealApi().createRun({ initial_cash_cents: 1, max_overdraft_cents: 0 });
    expect(bodies(fetch)[0].policy).toEqual({ allow_overdraft: false, max_overdraft_cents: 0 });
  });
  it('sends the chosen funding with an uploaded CSV', async () => {
    const fetch = live({ dataset_id: 'd', row_count: 200 }, { run_id: 'r' });
    await createRealApi().createRunFromOrganizer({ csv_text: 'x' }, { initial_cash_cents: 3000000000, max_overdraft_cents: 700000000 });
    expect(JSON.parse(fetch.mock.calls[1][1].body)).toEqual({ dataset_id: 'd', duration_steps: 200, seed: 42, scenario: 'NORMAL',
      initial_cash_cents: 3000000000, policy: { allow_overdraft: true, max_overdraft_cents: 700000000 } });
  });
  it('sends the chosen funding with a comparison', async () => {
    const fetch = live({ run_id: 'p' }, { results: [] });
    await createRealApi().runBacktest('r', { days: 7, initial_cash_cents: 3000000000, max_overdraft_cents: 0 });
    expect(bodies(fetch)[0]).toMatchObject({ initial_cash_cents: 3000000000, policy: { allow_overdraft: false, max_overdraft_cents: 0 } });
  });
});

describe('funding in the app', () => {
  it('starts, resets and compares with the amounts the user entered', async () => {
    const api = createMockApi({ latency: 0 }); const user = mount(api);
    const create = vi.spyOn(api, 'createRun'); const compare = vi.spyOn(api, 'runBacktest');
    await fill(user, 'Opening cash', '3,00,00,000'); await fill(user, 'Overdraft limit', '0');
    await user.click(screen.getByRole('button', { name: 'Create simulation' }));
    await screen.findByRole('button', { name: 'Advance one step' });
    const chosen = { initial_cash_cents: 3000000000, max_overdraft_cents: 0 };
    expect(create.mock.calls[0][0]).toMatchObject(chosen);
    expect(screen.getAllByTitle('₹3,00,00,000.00').length).toBeGreaterThan(0);
    await user.click(screen.getByRole('link', { name: 'Strategy Arena' }));
    expect(screen.getByLabelText('Opening cash', { exact: false })).toHaveValue('30000000');
    await user.click(screen.getByRole('button', { name: 'Run strategy comparison' }));
    await screen.findByText(/₹3.00Cr opening cash · ₹0.00 overdraft limit/, {}, { timeout: 15000 });
    expect(compare.mock.calls[0][1]).toMatchObject(chosen);
  }, 20000);
  it('does not start with an invalid amount', async () => {
    const api = createMockApi({ latency: 0 }); const create = vi.spyOn(api, 'createRun'); const user = mount(api);
    await fill(user, 'Opening cash', 'two crore');
    await user.click(screen.getByRole('button', { name: 'Create simulation' }));
    expect(await screen.findByRole('alert')).toHaveTextContent('Opening cash: enter an amount in rupees');
    expect(create).not.toHaveBeenCalled();
  });
  it('uses the entered amounts for an imported CSV and its comparison', async () => {
    const api = createMockApi({ latency: 0 }); const imported = vi.spyOn(api, 'createRunFromCashflows'); const user = mount(api, '/strategy-arena');
    await user.click(screen.getByRole('button', { name: 'Import cash flows' }));
    await user.upload(screen.getByLabelText('Cash flow CSV file'), new File(['timestamp,inflow_cents,outflow_cents\n2026-10-17T08:00:00Z,100,0\n2026-10-17T08:15:00Z,100,0'], 'mine.csv', { type: 'text/csv' }));
    await screen.findByText('mine.csv');
    const cash = within(screen.getByRole('dialog')).getByLabelText('Opening cash', { exact: false });
    await user.clear(cash); await user.type(cash, '12500000');
    await user.click(screen.getByRole('button', { name: 'Start CSV simulation' }));
    await screen.findByText('CSV replay');
    expect(imported.mock.calls[0][1]).toMatchObject({ initial_cash_cents: 1250000000, max_overdraft_cents: 1000000000 });
    expect(screen.getByLabelText('Opening cash', { exact: false })).toHaveValue('12500000');
  });
  it('carries amounts typed on the start card into the CSV import', async () => {
    const user = mount(createMockApi({ latency: 0 }));
    await fill(user, 'Opening cash', '45000000');
    await user.click(screen.getAllByRole('button', { name: 'Import cash flows' })[0]);
    await user.upload(screen.getByLabelText('Cash flow CSV file'), new File(['timestamp,inflow_cents,outflow_cents\n2026-10-17T08:00:00Z,100,0\n2026-10-17T08:15:00Z,100,0'], 'mine.csv', { type: 'text/csv' }));
    await screen.findByText('mine.csv');
    expect(within(screen.getByRole('dialog')).getByLabelText('Opening cash', { exact: false })).toHaveValue('45000000');
  });
  it('fills in enough opening cash from the low cash warning', async () => {
    const api = createMockApi({ latency: 0 }); const original = api.runBacktest;
    vi.spyOn(api, 'runBacktest').mockImplementation(async (...args) => ({ ...await original(...args), funding_shortfall: {
      opening_cash_cents: 2060000000, overdraft_limit_cents: 1000000000, peak_need_cents: 3961291537, extra_cash_needed_cents: 901291537 } }));
    const user = mount(api);
    await user.click(screen.getByRole('button', { name: 'Create simulation' }));
    await screen.findByRole('button', { name: 'Advance one step' });
    await user.click(screen.getByRole('link', { name: 'Strategy Arena' }));
    await user.click(screen.getByRole('button', { name: 'Run strategy comparison' }));
    await user.click(await screen.findByRole('button', { name: 'Use ₹2.91Cr opening cash' }, { timeout: 15000 }));
    const cash = screen.getByLabelText('Opening cash', { exact: false });
    expect(cash).toHaveValue('29100000'); expect(cash).toHaveFocus();
  }, 20000);
});

describe('preview engine', () => {
  const run = (extra) => backtest({ days: 7, scenario: 'HIGH_WITHDRAWAL', seed: 2026, strategies: ['ALL_CASH'], parameters: { multiplier_bps: 30000, duration_steps: 96 }, ...extra });
  it('borrows no more than the chosen overdraft limit', () => {
    const none = run({ initial_checking_cents: 100000000, overdraft_limit_cents: 0 });
    expect(none.results[0].borrowing_outstanding_cents).toBe(0);
    expect(none.results[0].failed_payouts).toBeGreaterThan(0);
    expect(none.funding_shortfall).toMatchObject({ overdraft_limit_cents: 0 });
    const large = run({ initial_checking_cents: 100000000, overdraft_limit_cents: 1000000000000 });
    expect(large.results[0].failed_payouts).toBe(0);
    expect(large.funding_shortfall).toBeNull();
  });
});
