import { act, fireEvent, render, screen, waitFor, within } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { describe, expect, it, vi } from 'vitest';
import { SimulationProvider, useSimulation } from '../src/context/SimulationContext';
import { createMockApi } from '../src/api/mockTreasuryApi';
import { AppRoutes } from '../src/App';
import { DecisionCard, TransactionFeed } from '../src/components/Treasury';
import ModelEvaluation from '../src/components/ModelEvaluation';

vi.mock('../src/components/Charts', () => ({
  TimeChart: ({ summary, series }) => <div role="img" aria-label={summary}>{series?.map((s) => s.name).join(', ')}</div>,
  ComparisonBars: ({ summary }) => <div role="img" aria-label={summary} />,
}));

function renderApp(api = createMockApi({ latency: 0 }), path = '/') {
  const user = userEvent.setup();
  render(<MemoryRouter initialEntries={[path]}><SimulationProvider api={api}><AppRoutes /></SimulationProvider></MemoryRouter>);
  return { user, api };
}
async function start(user) {
  await user.click(screen.getAllByRole('button', { name: /create simulation/i })[0]);
  await screen.findByRole('button', { name: 'Advance one step' });
}

describe('three-screen frontend workflow', () => {
  it('preserves an existing run when CSV initialization fails and retries the same CSV', async () => {
    const { user, api } = renderApp(); await start(user);
    const generated = vi.spyOn(api, 'createRun');
    const imported = vi.spyOn(api, 'createRunFromCashflows').mockRejectedValueOnce(new Error('CSV initialization interrupted.'));
    await user.click(screen.getByRole('button', { name: 'Import cash flows' }));
    await user.upload(screen.getByLabelText('Cash flow CSV file'), new File(['timestamp,inflow_cents,outflow_cents\n2026-10-17T08:00:00Z,100,0\n2026-10-17T08:15:00Z,100,0'], 'retry.csv', { type: 'text/csv' }));
    await screen.findByText('retry.csv');
    await user.click(screen.getByRole('button', { name: 'Start CSV simulation' }));
    await screen.findByText(/The simulation could not start/);
    await user.keyboard('{Escape}');
    expect(screen.getAllByTitle('₹2,00,00,000.00').length).toBeGreaterThan(0);
    await user.click(screen.getByRole('button', { name: 'Retry initialization' }));
    await screen.findByText('CSV replay');
    expect(imported).toHaveBeenCalledTimes(2);
    expect(imported.mock.calls[1][0].rows).toEqual(imported.mock.calls[0][0].rows);
    expect(generated).not.toHaveBeenCalled();
  });
  it('previews a CSV then replays and compares its flows without a generated fallback', async () => {
    const { user, api } = renderApp(undefined, '/strategy-arena');
    const imported = vi.spyOn(api, 'createRunFromCashflows');
    const generated = vi.spyOn(api, 'createRun');
    await user.click(screen.getByRole('button', { name: 'Import cash flows' }));
    const file = new File(['timestamp,inflow_cents,outflow_cents\n2026-10-17T08:00:00Z,12345,2345\n2026-10-17T08:15:00Z,20000,5000'], 'cashflows.csv', { type: 'text/csv' });
    await user.upload(screen.getByLabelText('Cash flow CSV file'), file);
    await screen.findByText('cashflows.csv');
    expect(imported).not.toHaveBeenCalled();
    expect(screen.getByRole('cell', { name: '₹123.45' })).toBeInTheDocument();
    await user.click(screen.getByRole('button', { name: 'Start CSV simulation' }));
    await screen.findByText('CSV replay');
    expect(imported).toHaveBeenCalledWith(expect.objectContaining({ rows: expect.arrayContaining([expect.objectContaining({ inflow_cents: 12345 })]) }), expect.any(Object));
    expect(generated).not.toHaveBeenCalled();
    expect(screen.getByRole('textbox', { name: 'Cash-flow source' })).toHaveValue('Imported CSV · original flows');
    await user.click(screen.getByRole('button', { name: 'Run strategy comparison' }));
    await screen.findByRole('heading', { name: 'Imported cash-flow outcomes' });
    await user.click(screen.getByRole('button', { name: 'Reset simulation' }));
    await waitFor(() => expect(imported).toHaveBeenCalledTimes(2));
    await screen.findByRole('button', { name: 'Advance one step' });
    expect(generated).not.toHaveBeenCalled();
  });
  it('takes a validated landing-page CSV straight into the command workspace', async () => {
    const { user, api } = renderApp(); const generated = vi.spyOn(api, 'createRun');
    expect(screen.getByRole('heading', { name: 'Treasury, in motion.' })).toBeInTheDocument();
    await user.click(screen.getByRole('button', { name: 'Import cash flows' }));
    await user.upload(screen.getByLabelText('Cash flow CSV file'), new File(['timestamp,inflow_cents,outflow_cents\n2026-10-17T08:00:00Z,100,0\n2026-10-17T08:15:00Z,100,0'], 'first-run.csv', { type: 'text/csv' }));
    await screen.findByText('first-run.csv');
    await user.click(screen.getByRole('button', { name: 'Start CSV simulation' }));
    await screen.findByText('CSV replay');
    expect(screen.getByRole('tab', { name: 'Overview' })).toHaveAttribute('aria-selected', 'true');
    expect(within(screen.getByRole('navigation', { name: 'Workspace taskbar' })).getByRole('link', { name: 'Command Center', exact: true })).toHaveAttribute('aria-current', 'page');
    expect(screen.queryByRole('heading', { name: 'Treasury, in motion.' })).not.toBeInTheDocument();
    expect(generated).not.toHaveBeenCalled();
  });
  it('rejects invalid CSV values while keeping the current run available', async () => {
    const { user, api } = renderApp(); await start(user);
    const imported = vi.spyOn(api, 'createRunFromCashflows');
    await user.click(screen.getByRole('button', { name: 'Import cash flows' }));
    await user.upload(screen.getByLabelText('Cash flow CSV file'), new File(['timestamp,inflow_cents,outflow_cents\n2026-10-17T08:00:00Z,1.20,0\n2026-10-17T08:15:00Z,1,0'], 'invalid.csv', { type: 'text/csv' }));
    expect(await screen.findByRole('alert')).toHaveTextContent(/Row 2/);
    expect(screen.getByRole('button', { name: 'Start CSV simulation' })).toBeDisabled();
    expect(imported).not.toHaveBeenCalled();
    await user.keyboard('{Escape}');
    expect(screen.queryByRole('dialog')).not.toBeInTheDocument();
    expect(screen.getByRole('button', { name: 'Import cash flows' })).toHaveFocus();
    expect(screen.getAllByTitle('₹2,00,00,000.00').length).toBeGreaterThan(0);
  });
  it('keeps CSV execution disabled in live mode without sending a file', async () => {
    const api = createMockApi({ latency: 0 }); api.mode = 'real';
    const imported = vi.spyOn(api, 'createRunFromCashflows');
    const { user } = renderApp(api);
    await user.click(screen.getByRole('button', { name: 'Import cash flows' }));
    await user.upload(screen.getByLabelText('Cash flow CSV file'), new File(['timestamp,inflow_cents,outflow_cents\n2026-10-17T08:00:00Z,100,0\n2026-10-17T08:15:00Z,100,0'], 'live.csv', { type: 'text/csv' }));
    await screen.findByText('live.csv');
    expect(screen.getByRole('button', { name: 'Start CSV simulation' })).toBeDisabled();
    expect(imported).not.toHaveBeenCalled();
  });
  it('lets visitors pause presentation motion and explore capital tiers without creating a run', async () => {
    const { user, api } = renderApp();
    const create = vi.spyOn(api, 'createRun');
    await user.click(screen.getByRole('button', { name: 'Pause motion' }));
    expect(screen.getByRole('button', { name: 'Resume motion' })).toHaveAttribute('aria-pressed', 'true');
    expect(document.querySelector('.landing-experience')).toHaveClass('presentation-paused');
    await user.click(screen.getByRole('button', { name: '02 Bonds' }));
    expect(screen.getByText('Market value, duration, and settlement timing in one view.')).toBeInTheDocument();
    expect(screen.getByRole('button', { name: '02 Bonds' })).toHaveAttribute('aria-pressed', 'true');
    expect(create).not.toHaveBeenCalled();
    await user.click(screen.getByRole('button', { name: 'Resume motion' }));
    expect(screen.getByRole('button', { name: 'Pause motion' })).toHaveAttribute('aria-pressed', 'false');
  });
  it('opens the first-visit story and enters the real dashboard from its main action', async () => {
    const { user } = renderApp();
    expect(screen.getByRole('heading', { name: 'Treasury, in motion.' })).toBeInTheDocument();
    expect(screen.getByRole('link', { name: /Explore the experience/ })).toHaveAttribute('href', '#landing-story');
    expect(screen.getByRole('heading', { name: /Compare the paths/ })).toBeInTheDocument();
    await user.click(screen.getByRole('button', { name: /Open Command Center/ }));
    await screen.findByRole('heading', { name: /Treasury Command Center/ });
    expect(screen.getAllByTitle('₹2,00,00,000.00').length).toBeGreaterThan(0);
  });
  it('opens the mobile navigation with keyboard focus and closes on Escape', async () => {
    const { user } = renderApp();
    const opener = screen.getByRole('button', { name: 'Open navigation' });
    await user.click(opener);
    expect(screen.getByRole('button', { name: 'Close navigation' })).toHaveAttribute('aria-expanded', 'true');
    expect(screen.getByRole('link', { name: 'Command Center', exact: true })).toHaveFocus();
    await user.keyboard('{Shift>}{Tab}{/Shift}');
    expect(screen.getByRole('button', { name: 'Close navigation' })).toHaveFocus();
    await user.keyboard('{Escape}');
    expect(screen.getByRole('button', { name: 'Open navigation' })).toHaveFocus();
    expect(document.querySelector('.workspace-main')).not.toHaveAttribute('inert');
  });
  it('loads the exact API balances and distinguishes actual from forecast', async () => {
    const { user } = renderApp(); await start(user);
    expect(screen.getAllByTitle('₹2,00,00,000.00').length).toBeGreaterThan(0);
    expect(screen.getByText('Realized interest')).toBeInTheDocument();
    await user.click(screen.getByRole('tab', { name: 'Forecasts' }));
    expect(screen.getByRole('img', { name: /Solid: observed/ })).toHaveTextContent('Actual net flow, Forecast net flow');
    expect(screen.getByText(/Mock environment/)).toBeInTheDocument();
  });
  it('keeps the scrollable landing page available after creating a simulation', async () => {
    const { user, api } = renderApp(); const create = vi.spyOn(api, 'createRun');
    await start(user);
    expect(screen.getByRole('navigation', { name: 'Workspace taskbar' })).toBeInTheDocument();
    await user.click(screen.getByRole('link', { name: 'Reserve Juggler home' }));
    expect(screen.getByRole('heading', { name: 'Treasury, in motion.' })).toBeInTheDocument();
    expect(screen.queryByRole('tab', { name: 'Overview' })).not.toBeInTheDocument();
    expect(screen.queryByRole('navigation', { name: 'Treasury workflow' })).not.toBeInTheDocument();
    await user.click(within(screen.getByRole('navigation', { name: 'Primary navigation' })).getByRole('link', { name: 'Command Center', exact: true }));
    expect(screen.getByRole('tab', { name: 'Overview' })).toHaveAttribute('aria-selected', 'true');
    expect(create).toHaveBeenCalledTimes(1);
  });
  it('uses a persistent workspace taskbar to change screens without resetting the run', async () => {
    const { user, api } = renderApp(); const create = vi.spyOn(api, 'createRun');
    await start(user);
    await user.click(screen.getByRole('button', { name: 'Advance one step' }));
    await screen.findByText(/Step 1 \/ /);
    const taskbar = () => within(screen.getByRole('navigation', { name: 'Workspace taskbar' }));
    await user.click(taskbar().getByRole('link', { name: 'Liquidity Shock Lab', exact: true }));
    expect(taskbar().getByRole('link', { name: 'Liquidity Shock Lab', exact: true })).toHaveAttribute('aria-current', 'page');
    await user.click(taskbar().getByRole('link', { name: 'Strategy Arena', exact: true }));
    expect(taskbar().getByRole('link', { name: 'Strategy Arena', exact: true })).toHaveAttribute('aria-current', 'page');
    await user.click(taskbar().getByRole('link', { name: 'Command Center', exact: true }));
    expect(screen.getByRole('tab', { name: 'Overview' })).toHaveAttribute('aria-selected', 'true');
    expect(screen.getByText(/Step 1 \/ /)).toBeInTheDocument();
    expect(create).toHaveBeenCalledTimes(1);
  });
  it('switches dashboard views with keyboard tabs while keeping one panel accessible', async () => {
    const { user } = renderApp(); await start(user);
    const overview = screen.getByRole('tab', { name: 'Overview' });
    overview.focus();
    await user.keyboard('{ArrowRight}');
    expect(screen.getByRole('tab', { name: 'Portfolio' })).toHaveFocus();
    expect(screen.getByRole('tab', { name: 'Portfolio' })).toHaveAttribute('aria-selected', 'true');
    expect(screen.getAllByRole('tabpanel')).toHaveLength(1);
    expect(screen.getByRole('tabpanel')).toHaveAttribute('aria-labelledby', screen.getByRole('tab', { name: 'Portfolio' }).id);
    await user.keyboard('{End}');
    expect(screen.getByRole('tab', { name: 'Activity' })).toHaveFocus();
    expect(screen.getByRole('tab', { name: 'Activity' })).toHaveAttribute('aria-selected', 'true');
    await user.keyboard('{Home}');
    expect(overview).toHaveFocus();
    expect(screen.getByText('Realized interest')).toBeInTheDocument();
  });
  it('keeps all workspace destinations accessible without opening a mobile menu', async () => {
    const previousMatchMedia = window.matchMedia;
    window.matchMedia = vi.fn().mockImplementation((media) => ({ matches: media === '(max-width: 760px)', media, addEventListener: vi.fn(), removeEventListener: vi.fn() }));
    try {
      const { user } = renderApp(undefined, '/shock-lab');
      const taskbar = within(screen.getByRole('navigation', { name: 'Workspace taskbar' }));
      expect(taskbar.getByRole('link', { name: 'Command Center', exact: true })).toBeVisible();
      expect(taskbar.getByRole('link', { name: 'Liquidity Shock Lab', exact: true })).toBeVisible();
      await user.click(taskbar.getByRole('link', { name: 'Strategy Arena', exact: true }));
      expect(screen.getByRole('heading', { name: /Treasury Strategy Arena/ })).toBeInTheDocument();
      expect(screen.queryByRole('button', { name: 'Open navigation' })).not.toBeInTheDocument();
    } finally { window.matchMedia = previousMatchMedia; }
  });
  it('schedules HIGH_WITHDRAWAL then observes two real snapshots and compares strategies', async () => {
    const { user, api } = renderApp(); const scenarioSpy = vi.spyOn(api, 'applyScenario');
    const originalBacktest = api.runBacktest; let finishBacktest;
    vi.spyOn(api, 'runBacktest').mockImplementation(async (...args) => {
      await new Promise((resolve) => { finishBacktest = resolve; });
      return originalBacktest(...args);
    });
    await start(user); await user.click(screen.getByRole('link', { name: 'Liquidity Shock Lab' }));
    await user.click(screen.getByRole('button', { name: 'Trigger scenario' }));
    await screen.findByText(/Shock scheduled — advance simulation/);
    expect(scenarioSpy).toHaveBeenCalledWith(expect.any(String), expect.objectContaining({ scenario: 'HIGH_WITHDRAWAL', parameters: expect.objectContaining({ multiplier_bps: 30000 }) }), expect.any(Object));
    await user.click(screen.getByRole('button', { name: 'Advance one step' }));
    await screen.findByText('Event observed');
    expect(screen.queryByText(/Shock scheduled — advance simulation/)).not.toBeInTheDocument();
    await user.click(screen.getByRole('link', { name: 'Strategy Arena' }));
    await user.click(screen.getByRole('button', { name: /Run strategy comparison/ }));
    expect(screen.getByText('Loading confirmed simulation state…')).toBeInTheDocument();
    expect(screen.queryByText('7-day treasury outcomes')).not.toBeInTheDocument();
    await act(async () => { finishBacktest(); });
    await screen.findByText('7-day treasury outcomes', {}, { timeout: 15000 });
    expect(screen.getByRole('cell', { name: 'Net financial benefit', exact: true })).toBeInTheDocument();
    expect(screen.getByText('Model evaluation not available')).toBeInTheDocument();
    expect(screen.getByText(/not measured project or ML performance/)).toBeInTheDocument();
  }, 20000);
  it('says so when the comparison never had enough money to pay everyone', async () => {
    const { user, api } = renderApp(); const original = api.runBacktest;
    vi.spyOn(api, 'runBacktest').mockImplementation(async (...args) => ({ ...await original(...args), funding_shortfall: {
      opening_cash_cents: 2000000000, overdraft_limit_cents: 5000000000, peak_need_cents: 9000000000, extra_cash_needed_cents: 2001000000 } }));
    await start(user);
    await user.click(screen.getByRole('link', { name: 'Strategy Arena' }));
    await user.click(screen.getByRole('button', { name: /Run strategy comparison/ }));
    const warning = await screen.findByText(/not enough money for any strategy to pay every customer/, {}, { timeout: 15000 });
    expect(warning.closest('[role=alert]')).toHaveTextContent('₹2.00Cr more opening cash');
    expect(screen.getByText(/No strategy could pay every customer/)).toBeInTheDocument();
  }, 20000);
  it('applies validated policy fields and displays the accepted confidence', async () => {
    const { user, api } = renderApp(); const spy = vi.spyOn(api, 'updatePolicy');
    await start(user); await user.click(screen.getByRole('link', { name: 'Liquidity Shock Lab' }));
    await user.selectOptions(screen.getByLabelText('Risk percentile'), '99');
    await user.click(screen.getByRole('button', { name: /Apply policy/ }));
    await screen.findByText('Active confidence: 99%');
    expect(spy).toHaveBeenCalledWith(expect.any(String), expect.objectContaining({ risk_percentile: 99, operational_buffer_cents: 50000000 }), expect.any(Object));
  });
  it('offers only the policy settings the live engine uses', async () => {
    const api = { ...createMockApi({ latency: 0 }), mode: 'real' }; const spy = vi.spyOn(api, 'updatePolicy');
    const { user } = renderApp(api);
    await start(user); await user.click(screen.getByRole('link', { name: 'Liquidity Shock Lab' }));
    for (const name of ['Risk percentile', /Vault annual rate/, 'Lock duration (steps)', 'Early exit penalty (bps)']) {
      expect(screen.queryByLabelText(name)).not.toBeInTheDocument();
    }
    await user.clear(screen.getByLabelText('Safety buffer (₹)')); await user.type(screen.getByLabelText('Safety buffer (₹)'), '600000');
    await user.click(screen.getByRole('button', { name: /Apply policy/ }));
    await screen.findByText(/Active buffer: ₹6/);
    expect(spy).toHaveBeenCalledWith(expect.any(String), expect.objectContaining({ operational_buffer_cents: 60000000 }), expect.any(Object));
  });
  it('describes what each strategy really does in live mode', async () => {
    const { user } = renderApp({ ...createMockApi({ latency: 0 }), mode: 'real' });
    await start(user); await user.click(screen.getByRole('link', { name: 'Strategy Arena' }));
    expect(await screen.findByText('Always keeps the same ₹5 lakh in cash.')).toBeInTheDocument();
    expect(screen.queryByText(/₹1\.4 crore/)).not.toBeInTheDocument();
  });
  it('shows network errors and never substitutes demo success in real mode', async () => {
    const api = { ...createMockApi({ latency: 0 }), mode: 'real', health: vi.fn().mockRejectedValue(new Error('Backend unavailable')) };
    const { user } = renderApp(api);
    await user.click(screen.getAllByRole('button', { name: /Create simulation/ })[0]);
    expect(await screen.findByRole('alert')).toHaveTextContent('Backend unavailable');
    expect(screen.queryByTitle('₹2,00,00,000.00')).not.toBeInTheDocument();
  });
});

describe('decision accuracy and transaction direction', () => {
  const base = { timestamp: '2026-10-17T08:15:00Z', amount_cents: 500000000, pre_checking_cents: 2000000000, post_checking_cents: 1500000000, explanation: ['An API-provided rationale.'] };
  it.each(['HOLD', 'SWEEP', 'WITHDRAW', 'LIQUIDITY_WARNING'])('renders %s and keeps recommendations separate from execution', (action) => {
    render(<DecisionCard snapshot={{ decision: { ...base, action, executed: false }, forecast: {} }} />);
    expect(screen.getByText(action.replaceAll('_', ' '))).toBeInTheDocument();
    expect(screen.getByText('Recommended · not executed')).toBeInTheDocument();
    expect(screen.queryByText('Executed')).not.toBeInTheDocument();
  });
  it('shows confirmed execution and an early-redemption penalty', () => {
    render(<DecisionCard snapshot={{ decision: { ...base, action: 'WITHDRAW', executed: true, penalty_cents: 250000 }, forecast: {} }} />);
    expect(screen.getByText('Executed')).toBeInTheDocument(); expect(screen.getByText('Redemption penalty: ₹2,500.00')).toBeInTheDocument();
  });
  it('does not double-count uncertainty for scenario-quantile reserves', () => {
    render(<DecisionCard snapshot={{ decision: { ...base, action: 'HOLD', executed: false, risk_method: 'SCENARIO_QUANTILE', quantile_shortfall_cents: 500000, uncertainty_buffer_cents: 100000 }, forecast: {} }} />);
    expect(screen.getByText('Scenario percentile shortfall')).toBeInTheDocument(); expect(screen.queryByText('Uncertainty buffer')).not.toBeInTheDocument();
  });
  it('colors and signs settlements using direction, not type', () => {
    render(<TransactionFeed transactions={[
      { id: 'in', type: 'MERCHANT_SETTLEMENT', direction: 'INFLOW', amount_cents: 10000, source: 'Incoming settlement', timestamp: base.timestamp },
      { id: 'out', type: 'MERCHANT_SETTLEMENT', direction: 'OUTFLOW', amount_cents: 20000, source: 'Outgoing settlement', timestamp: base.timestamp },
    ]} />);
    expect(screen.getByText('+₹100.00')).toHaveClass('positive'); expect(screen.getByText('−₹200.00')).not.toHaveClass('positive');
  });
  it('displays supplied model measurements even when ML is worse', () => {
    render(<ModelEvaluation evaluation={{ baseline: { model_version: 'base-1', mae_cents: 10000, rmse_cents: 15000 }, ml: { model_version: 'ml-1', mae_cents: 12000, rmse_cents: 17000 }, sample_count: 100, started_at: '2026-10-01T00:00:00Z', ended_at: '2026-10-02T00:00:00Z' }} />);
    expect(screen.getByText('−20.0% MAE improvement')).toBeInTheDocument();
    expect(screen.getByText('₹120.00')).toBeInTheDocument();
  });
  it('preserves zero in measured model errors', () => {
    render(<ModelEvaluation evaluation={{ baseline: { mae_cents: 0, rmse_cents: 0 }, ml: { mae_cents: 0, rmse_cents: 0 }, sample_count: 20 }} />);
    expect(screen.getAllByText('₹0.00')).toHaveLength(4);
    expect(screen.queryByText(/MAE improvement/)).not.toBeInTheDocument();
  });
});

function Controls() {
  const sim = useSimulation();
  return <><button onClick={() => sim.createRun()}>Initialize</button><button onClick={sim.advance}>Advance</button><button onClick={sim.play}>Play</button><button onClick={sim.pause}>Pause</button><output>{sim.snapshot?.step ?? 'none'}</output><span>{sim.notice}</span></>;
}
describe('playback concurrency', () => {
  it('allows only one in-flight advance for repeated clicks', async () => {
    const api = createMockApi({ latency: 15 }); const advance = vi.spyOn(api, 'advanceRun');
    render(<SimulationProvider api={api}><Controls /></SimulationProvider>);
    fireEvent.click(screen.getByText('Initialize')); await screen.findByText('0');
    fireEvent.click(screen.getByText('Advance')); fireEvent.click(screen.getByText('Advance'));
    await screen.findByText('1'); expect(advance).toHaveBeenCalledTimes(1);
  });
  it('reconciles a stale step without repeating the failed mutation', async () => {
    const api = createMockApi({ latency: 0 });
    vi.spyOn(api, 'advanceRun').mockRejectedValueOnce(Object.assign(new Error('stale'), { status: 409 }));
    render(<SimulationProvider api={api}><Controls /></SimulationProvider>);
    fireEvent.click(screen.getByText('Initialize')); await screen.findByText('0');
    fireEvent.click(screen.getByText('Advance'));
    await screen.findByText(/run advanced elsewhere/); expect(api.advanceRun).toHaveBeenCalledTimes(1);
  });
  it('pauses playback before the scheduled first advance', async () => {
    const api = createMockApi({ latency: 0 }); const advance = vi.spyOn(api, 'advanceRun');
    render(<SimulationProvider api={api}><Controls /></SimulationProvider>);
    fireEvent.click(screen.getByText('Initialize')); await screen.findByText('0');
    fireEvent.click(screen.getByText('Play')); fireEvent.click(screen.getByText('Pause'));
    await act(async () => { await new Promise((resolve) => setTimeout(resolve, 500)); });
    expect(advance).not.toHaveBeenCalled();
  });
});
