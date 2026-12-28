# Graph Report - reserve-juggler  (2026-12-28)

## Corpus Check
- 267 files · ~279,161 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 20 file(s) not represented in the graph (top: .log 9, (none) 6, .example 2)

## Summary
- 3226 nodes · 9263 edges · 165 communities (146 shown, 19 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 1047 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `d37e5b26`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- v1_contracts.py
- mockEngine.js
- test_liquidity_risk.py
- SimulationContext.jsx
- frontend_contract_smoke.py
- four_tier_demo.py
- TreasuryDecisionEngine
- test_checkpoint_verification.py
- demo.py
- hourly_engine.py
- pipeline.py
- MEMBER3_SPEC.md
- test_service.py
- four_tier_demo.py
- TreasuryDashboard.jsx
- four_tier.py
- test_organizer_data.py
- Historical backtest service contract
- pathlib
- treasury_adapter.py
- test_financial_math.py
- test_shortfall_pricing.py
- reports.py
- SimulationRun
- organizer.py
- test_ml_forecasting.py
- package.json
- test_optimizer.py
- service.py
- SharedRuntimeFactory
- backend
- decision-engine.md
- CashflowImport.jsx
- CashFlowBucket
- Quantitative engine contract v1
- scenarios.py
- test_decisions.py
- runtime.py
- app/backtesting/__init__.py
- CashflowImport.jsx
- runs.py
- MEMBER_2_SPEC.md
- fixture
- PortfolioInspector.jsx
- react
- steps
- Reserve Juggler
- test_persistence.py
- instrument_economics.py
- 30. BACKEND TESTING REQUIREMENTS
- treasury.py
- test_stress_scenarios.py
- PolicyPatch
- 45. FRONTEND TESTING REQUIREMENTS
- test_hourly_forecasting.py
- run_service.py
- Pre-RJ-M1-10 canonical contract check
- schemas.py
- test_persistence.py
- reserve_juggler_v1.simulation_runs
- README.md
- optimizer.py
- Task Log
- Core runtime release checkpoints
- HourlyCashFlowBucket
- main
- pytest
- Submission hotfix — reproducible demo
- 2. Canonical Frontend Data Models
- 50. PARALLEL DEVELOPMENT RULES
- 24. DATABASE DESIGN
- 42. FINAL DELIVERABLES
- Reserve Juggler backend and engine integration contract
- model_validator
- ForecastResult
- 31. FINANCIAL INVARIANTS
- json
- 35. PARALLEL DEVELOPMENT RULES
- 40. JUDGE-READY TECHNICAL EXPLANATIONS
- 55. REQUIRED FINAL HANDOFF
- PENDING BACKEND MAPPINGS FOR MEMBER 2 (FASTAPI INTEGRATION)
- Prototype release / RJ-M1-16 handoff
- 49. MEMBER 3 DEVELOPMENT TIMELINE
- BacktestRequest
- GRAPHIFY — MANDATORY PROJECT KNOWLEDGE GRAPH
- configuration_identity
- 21. STRESS SCENARIO ENGINE
- 34. MEMBER 2 DEVELOPMENT TIMELINE
- 41. DEFINITION OF DONE
- 23. INTERACTIVE TREASURY POLICY CONTROLS
- 41. LOADING, EMPTY AND ERROR STATES
- CSV import and simulation workflow
- 11. TREASURY KPI CARDS
- 51. MANDATORY DEMO EXPERIENCE
- 54. FRONTEND DEFINITION OF DONE
- Reserve Juggler frontend
- step_simulation_hour
- 12. TRANSACTION DISTRIBUTION MODEL
- 23. FINANCIAL PERFORMANCE METRICS
- Frontend architecture
- Visual redesign — 17 October 2026
- 21. SHOCK SCENARIO CONFIGURATION
- 28. PERFORMANCE CHARTS
- Deterministic frontend development model
- TransactionGenerator
- 11. SYNTHETIC TRANSACTION GENERATOR
- 16. YIELD VAULT LEDGER
- 18. EMERGENCY LIQUIDITY AND PAYOUT FAILURES
- 22. STRATEGY BACKTESTING
- 26. API REQUEST AND RESPONSE EXAMPLES
- CashFlowForecaster
- API contract gaps and frontend target
- F0 — Preserve the existing frontend
- Frontend handoff — 17 October 2026
- 13. CURRENT TREASURY DECISION CARD
- 19. SIMULATION STEP EXECUTION
- 37. EARLY HANDOFF TO MEMBER 1
- CSV input
- Member 1 integration status — 2026-10-18
- 25. SCREEN 3 — TREASURY STRATEGY ARENA
- 38. INDEPENDENT MOCK API
- 15. CHECKING ACCOUNT LEDGER
- 17. EARLY VAULT REDEMPTION
- 20. INTEGRATION WITH MEMBER 1
- 28. BACKTEST IMPLEMENTATION DETAILS
- 29. FRONTEND INTEGRATION SUPPORT
- 2. PROJECT PROBLEM STATEMENT
- Final built-client browser verification
- 12. SIMULATION STATUS AND PLAYBACK
- 14. DECISION EXPLAINABILITY PANEL
- 2. UNDERSTAND THE COMPLETE TEAM STRUCTURE
- 42. RESPONSIVE DESIGN
- 47. INTEGRATION WITH MEMBER 2
- 4. FRONTEND OBJECTIVE
- 8. VISUAL DESIGN REQUIREMENTS
- PULL_REQUEST_TEMPLATE.md
- Repository Audit & Workstream Specification — Member 1
- .compare
- GIT MILESTONE RULE — MANDATORY
- run_case
- Organizer historical data foundation
- 19. RECENT TRANSACTIONS FEED
- 3. PROJECT PROBLEM STATEMENT
- MEMBER 3 — COMPLETE DEVELOPMENT AGENT PROMPT
- import_dataset
- Task Log
- test_priced_reserve_runtime.py
- datetime
- For developers
- normalize_strategy_id
- VaultTerms
- Pre-RJ-M1-10 canonical contract check
- ResizeObserverMock
- get_recent_transactions

## God Nodes (most connected - your core abstractions)
1. `execute_hourly_step()` - 88 edges
2. `SimulationRun` - 72 edges
3. `OrganizerObservation` - 63 edges
4. `fixture()` - 54 edges
5. `LedgerEntry` - 48 edges
6. `Contract` - 44 edges
7. `create_run()` - 44 edges
8. `create_simulation_run()` - 43 edges
9. `CashAccount` - 42 edges
10. `request()` - 42 edges

## Surprising Connections (you probably didn't know these)
- `Schema, precision, and immutability` --references--> `HourlyObservation`  [INFERRED]
  docs/organizer-data.md → backend/app/data/organizer.py
- `Chronological Evaluation and Metrics Report` --references--> `HourlyModelEvaluationReport`  [INFERRED]
  docs/member1/ENGINE_CONTRACT.md → treasury_intelligence/ml_forecasting.py
- `[RJ-M1-11] Four-Tier Treasury Optimizer` --references--> `recommend_four_tier_allocation()`  [INFERRED]
  docs/member1/PROGRESS.md → treasury_intelligence/optimizer.py
- `Verification` --references--> `read_hour_receipt()`  [INFERRED]
  docs/CSV_IMPORT_WORKFLOW.md → backend/app/backtesting/runtime.py
- `Database/backend mapping` --references--> `CreateRunRequest`  [INFERRED]
  ENGINE_CONTRACT.md → backend/app/v1_contracts.py

## Import Cycles
- None detected.

## Communities (165 total, 19 thin omitted)

### Community 0 - "v1_contracts.py"
Cohesion: 0.12
Nodes (29): RunReport, get_simulation_forecast(), AggregatesSnapshot, BacktestResult, CashFlowBucket, ContractModel, DatasetImported, DecisionsResponse (+21 more)

### Community 1 - "mockEngine.js"
Cohesion: 0.08
Nodes (69): treasuryApi, ApiError, requestJson(), createMockApi(), delay(), engineFunding(), createRealApi(), flattenBacktestMetrics() (+61 more)

### Community 2 - "test_liquidity_risk.py"
Cohesion: 0.10
Nodes (59): calculate(), path(), policy(), request(), state(), test_adverse_outflows_monotonically_increase_reserve(), test_bond_equity_stress_and_liquidation_penalties(), test_booked_maturity_not_counted_again_and_duplicate_rejected() (+51 more)

### Community 3 - "SimulationContext.jsx"
Cohesion: 0.12
Nodes (21): App(), AppRoutes(), ErrorBoundary, emptyData, SimulationContext, SimulationProvider(), DEFAULT_RUN, LIVE_OVERDRAFT_LIMIT (+13 more)

### Community 4 - "frontend_contract_smoke.py"
Cohesion: 0.11
Nodes (41): audit_backtest_result(), audit_cents_fields(), audit_four_tier(), audit_snapshot_contract_extras(), backend_down(), check_advance(), check_backtest(), check_create() (+33 more)

### Community 5 - "four_tier_demo.py"
Cohesion: 0.10
Nodes (19): observations(), test_demo_bond_quote_is_not_horizon_cash_income(), test_demo_deterministic_reproducibility(), test_demo_json_serialization_roundtrip(), test_full_demo_suite_execution(), test_resolve_organizer_dataset_path(), test_scenario_1_allowed_repo_sweep(), test_scenario_2_repo_unavailable_outside_17h() (+11 more)

### Community 6 - "TreasuryDecisionEngine"
Cohesion: 0.24
Nodes (6): TreasuryDecisionEngine, test_hold_decision_in_corridor(), test_liquidity_warning_on_extreme_insolvency(), test_required_reserve_calculation(), test_sweep_decision_on_excess_cash(), test_withdraw_decision_on_liquidity_deficit()

### Community 7 - "test_checkpoint_verification.py"
Cohesion: 0.07
Nodes (39): BacktestReportService, _sanitize(), execute_persisted_hour(), OverdraftLiability, apply_simulation_scenario(), ScenarioRequest, funded_market_position(), test_first_two_observations_are_executed_once() (+31 more)

### Community 8 - "demo.py"
Cohesion: 0.12
Nodes (25): [RJ-M1-05] Standalone Treasury Decision Pipeline and Demo, test_pipeline_cli_demo_execution(), test_pipeline_deterministic_reproducibility(), test_pipeline_high_withdrawal_stress(), test_pipeline_json_serialization_roundtrip(), test_pipeline_locked_vault_insufficient_liquidity(), test_pipeline_normal_operation(), test_pipeline_successful_hold() (+17 more)

### Community 9 - "hourly_engine.py"
Cohesion: 0.07
Nodes (41): BondPosition, Cents, EquityPosition, exact(), ExactNumeric, InvestmentMovement, LedgerEntry, LiquidityBreach (+33 more)

### Community 10 - "pipeline.py"
Cohesion: 0.14
Nodes (16): test_interest_rounding_zero_and_decimal_context_independence(), test_invalid_money(), test_invalid_rates_durations_and_flags(), test_surplus_does_not_add_vault_cash(), early_redemption_penalty(), expected_net_economic_benefit(), _rate(), simple_annualized_vault_yield() (+8 more)

### Community 11 - "MEMBER3_SPEC.md"
Cohesion: 0.03
Nodes (59): 10. SCREEN 1 — TREASURY COMMAND CENTER, 15. CASH-FLOW CHART, 16. FORECAST CHART, 17. CASH ALLOCATION VISUALIZATION, 18. VAULT POSITIONS PANEL, 1. YOUR ROLE AND MISSION, 20. SCREEN 2 — LIQUIDITY SHOCK LAB, 22. BEFORE-AND-AFTER STRESS COMPARISON (+51 more)

### Community 12 - "test_service.py"
Cohesion: 0.09
Nodes (40): journal(), ScriptedFactory, ScriptedRun, state(), receipt(), test_negative_interest_and_unpaid_positive_accrual_remain_separate(), test_optional_retention_preserves_default_and_returns_real_child_ids(), test_comparison_projection_maps_frontend_names_without_hiding_accounting() (+32 more)

### Community 13 - "four_tier_demo.py"
Cohesion: 0.06
Nodes (52): [RJ-M1-12] Multi-Asset Monte Carlo Risk, evaluate_allocation_candidates(), evaluate_forecasting_models(), generate_risk_scenarios(), run_scenario_liquidity_shortage(), _calculate(), calculate_four_tier_liquidity_risk(), collect() (+44 more)

### Community 14 - "TreasuryDashboard.jsx"
Cohesion: 0.15
Nodes (43): ArenaAnalytics(), amountTick(), amountTooltip(), axis, commonMargin, ComparisonBars(), TimeChart(), tooltip (+35 more)

### Community 15 - "four_tier.py"
Cohesion: 0.07
Nodes (24): Member 2: four-tier contract boundary, _all_assets(), AllocationTarget, CostBreakdown, ExposureConstraint, FourTierContract, FourTierPortfolioState, FourTierRecommendationRequest (+16 more)

### Community 16 - "test_organizer_data.py"
Cohesion: 0.08
Nodes (24): HourlyObservation, OrganizerDatasetSource, Organizer treasury CSV (authoritative hourly source), dataset(), raw_rows(), test_dataset_validation_rejects_invalid_records(), test_environment_configuration(), test_exact_diagnostics_under_low_decimal_context() (+16 more)

### Community 17 - "Historical backtest service contract"
Cohesion: 0.04
Nodes (46): 1. Integration contract: Conservative historical-data availability, 3. Verification evidence against exact checkpoint `43c275c3efaf7ed986d92d732c55583f096ccadf`, 4. Acceptance checklist and release gating, API and orchestration acceptance, Authorized runtime/API ownership checkpoint (2026-10-18), Calling interface, Canonical optimizer verification, Conservative historical publication cutoff and execution receipt checkpoint — 43c275c (2026-10-18) (+38 more)

### Community 18 - "pathlib"
Cohesion: 0.05
Nodes (21): get_db(), http_error(), root(), unexpected_error(), validation_error(), get_health(), advance_simulation_step(), StepRequest (+13 more)

### Community 19 - "treasury_adapter.py"
Cohesion: 0.05
Nodes (40): open_overdrafts(), repo_interest_cents(), build_four_tier_policy(), evaluate_liquidity_risk(), _ForecastObservation, get_hourly_forecasts_from_db(), get_information_cutoff(), get_published_observation() (+32 more)

### Community 20 - "test_financial_math.py"
Cohesion: 0.16
Nodes (21): context(), maturity(), path(), test_booked_maturity_is_not_counted_again(), test_expected_net_benefit_can_be_negative(), test_five_million_one_day_interest(), test_fourteen_million_reserve(), test_frozen_reserve_api_rounds_up_and_uses_path() (+13 more)

### Community 21 - "test_shortfall_pricing.py"
Cohesion: 0.17
Nodes (13): flows(), price(), test_break_risk_is_weighed_against_yield_when_overdraft_is_off(), test_rare_shortfall_is_borrowed_when_overdraft_can_absorb_it(), test_replayed_nights_use_only_what_was_published_then(), test_reserve_respects_floor_and_does_not_hide_a_cash_shortage(), test_same_shortfall_is_reserved_for_when_borrowing_is_expensive_or_likely(), test_scenarios_accept_publication_delay_but_never_future_flows() (+5 more)

### Community 22 - "reports.py"
Cohesion: 0.10
Nodes (13): AccountingMetrics, AccountingTotals, BacktestReport, frontend_metrics(), FrontendFinancialMetrics, funding_shortfall(), FundingShortfall, project_comparison() (+5 more)

### Community 23 - "SimulationRun"
Cohesion: 0.09
Nodes (41): CashAccount, OrganizerObservation, PortfolioValuation, SimulationRun, execute_hourly_step(), create_simulation_run(), CreateRunRequest, test_reactive_first_decision_is_invariant_to_unavailable_current_flow() (+33 more)

### Community 24 - "organizer.py"
Cohesion: 0.11
Nodes (21): _configured_path(), DatasetValidation, DatasetValidationError, _exact_difference(), _exact_total(), FrozenModel, ReconciliationSummary, ValidationIssue (+13 more)

### Community 25 - "test_ml_forecasting.py"
Cohesion: 0.09
Nodes (28): [RJ-M1-09] Hourly ML Forecasting and Evaluation, test_hourly_forecast_config_defaults_and_validation(), test_chronological_evaluation_framework_metrics(), test_comparison_of_two_lightweight_models(), test_extract_ml_features_timing_and_no_lookahead(), test_fitted_artifact_cannot_be_used_before_calibration_cutoff(), test_forecast_hourly_cashflows_with_ml_model(), test_full_dataset_ml_evaluation_if_present() (+20 more)

### Community 26 - "package.json"
Cohesion: 0.07
Nodes (34): dependencies, lucide-react@^0.468.0, react@^19.0.0, react-dom@^19.0.0, react-router-dom@^7.18.4, recharts@^3.10.1, devDependencies, jsdom@^26.1.0 (+26 more)

### Community 27 - "test_optimizer.py"
Cohesion: 0.19
Nodes (38): asset(), optimize(), portfolio(), request(), test_all_four_tiers_can_be_recommended_in_one_constrained_plan(), test_bond_and_equity_exposure_caps_and_positive_quantities(), test_debt_repayment_is_compared_to_investing(), test_declared_bond_yield_never_automatically_becomes_a_coupon() (+30 more)

### Community 28 - "service.py"
Cohesion: 0.11
Nodes (20): ComparisonResult, Contract, EngineState, HistoryPoint, HourReceipt, ScenarioSpec, StrategyMetrics, EngineCapabilities (+12 more)

### Community 29 - "SharedRuntimeFactory"
Cohesion: 0.15
Nodes (17): DecisionFrame, ExecutionFrame, HourlyRun, PersistedHourlyRun, SharedRuntimeFactory, receipts(), EngineContractError, observation_digest() (+9 more)

### Community 30 - "backend"
Cohesion: 0.06
Nodes (40): build, condition, container_name, depends_on, environment, healthcheck, ports, restart (+32 more)

### Community 31 - "decision-engine.md"
Cohesion: 0.18
Nodes (10): 1. Overview & Objective, 2.1. Expected Liquidity Requirement ($L_{req}$), 2.2. Forecast Uncertainty ($\sigma_{forecast}$), 2.3. Operational Safety Buffer ($B_{safety}$), 2.4. Recommended Liquid Reserve ($R_{req}$), 2. Mathematical & Quantitative Framework, 3. Liquidity Gap & Deployable Cash, 4. Decision Rule Logic (+2 more)

### Community 32 - "CashflowImport.jsx"
Cohesion: 0.13
Nodes (20): CashflowImport(), headers, organizerSample, readText(), sample, FundingFields(), hint(), InteractiveBackgroundCanvas() (+12 more)

### Community 33 - "CashFlowBucket"
Cohesion: 0.16
Nodes (19): make_history(), test_causality_and_input_validation(), test_correct_lag_alignment(), test_feature_matrix_generation(), test_forecast_horizons_1_2_4_96(), test_json_serialization_roundtrip(), test_nonnegative_predicted_inflow_outflow(), test_reproducible_predictions() (+11 more)

### Community 34 - "Quantitative engine contract v1"
Cohesion: 0.05
Nodes (39): Additive recommendation interface, Baseline Behavior and Fallback Governance, Bonds and equity, Canonical boundary and integration, Causal Hourly Feature Engineering, Deterministic P0 search and limitations, Emergency overdraft and portfolio summary, Executable Demo (+31 more)

### Community 35 - "scenarios.py"
Cohesion: 0.22
Nodes (10): apply_scenario(), _delay(), _end(), _events(), _held_back(), _multiplier(), running_event(), scenario_history() (+2 more)

### Community 36 - "test_decisions.py"
Cohesion: 0.18
Nodes (34): decide(), forecast(), policy(), terms(), test_action_precedence_deficit_before_window_minimum_or_investment(), test_aggregate_cover_requires_separate_multi_vault_plan(), test_capped_below_minimum(), test_delayed_withdrawal_cannot_meet_immediate_deficit() (+26 more)

### Community 37 - "runtime.py"
Cohesion: 0.22
Nodes (8): read_hour_receipt(), _rows(), RuntimeReceiptUnavailable, _state(), _valuation(), OverdraftMovement, unpaid_withdrawals(), test_run_state_is_isolated_and_receipt_reader_rejects_missing_evidence()

### Community 38 - "app/backtesting/__init__.py"
Cohesion: 0.17
Nodes (9): ExecutionReceiptAdapter, make_order(), test_bundle_reconciles_positions_cash_debt_and_nav(), test_insufficient_funds_payout_and_overdraft_use(), test_partial_sale_receipt_preserves_fill_and_basis_reconciliation(), test_purchase_receipt_preserves_executed_details_and_reconciles(), test_receipt_adapter_is_idempotent(), test_rejected_trade_preserves_rejection_reason_without_mutation() (+1 more)

### Community 39 - "CashflowImport.jsx"
Cohesion: 0.14
Nodes (20): checkSize(), fail(), HEADERS, MAX_CENTS, parseCashflowCsv(), parseCents(), parseCsvRecords(), parseTimestamp() (+12 more)

### Community 40 - "runs.py"
Cohesion: 0.30
Nodes (10): advance(), create_run(), decisions(), forecast(), history(), policy(), report(), scenario() (+2 more)

### Community 41 - "MEMBER_2_SPEC.md"
Cohesion: 0.06
Nodes (32): 10. SIMULATION INITIALIZATION, 13. HISTORICAL DATA GENERATION, 14. REAL-TIME TRANSACTION AGGREGATOR, 1. YOUR ROLE AND MISSION, 25. FASTAPI CONTRACT, 27. API ERROR HANDLING, 32. DOCKER AND ENVIRONMENT MANAGEMENT, 33. PERFORMANCE REQUIREMENTS (+24 more)

### Community 42 - "fixture"
Cohesion: 0.14
Nodes (23): pg_url(), session(), fixture(), test_all_four_positions_and_overdraft_liability_are_separate(), test_cannot_claim_evaluation_without_reference_or_realized_estimates(), test_cash_ledger_requires_integer_cents(), test_csv_booleans_without_accepting_numbers(), test_exact_sixteen_source_fields_and_independent_net_flow() (+15 more)

### Community 43 - "PortfolioInspector.jsx"
Cohesion: 0.18
Nodes (19): colors, icons, names, number(), percent(), PortfolioInspector(), Recommendation(), canonicalHourlyForecast() (+11 more)

### Community 44 - "react"
Cohesion: 0.13
Nodes (13): bentoItems, cores, CapitalFlow(), tiers, InteractiveSandbox(), LandingExperience(), windows, PresentationScene() (+5 more)

### Community 45 - "steps"
Cohesion: 0.07
Nodes (37): name, runs-on, steps, name, runs-on, steps, POSTGRES_DB, POSTGRES_PASSWORD (+29 more)

### Community 46 - "Reserve Juggler"
Cohesion: 0.17
Nodes (12): An example, Does it work?, Reserve Juggler, The full version, The problem, in everyday terms, The quick way: preview with made-up data, Try it on your computer, What it can't do yet (+4 more)

### Community 47 - "test_persistence.py"
Cohesion: 0.13
Nodes (16): DatasetMetadata, OrganizerDataset, apply_migrations(), DatasetSource, DatasetRepository, store_upload(), StoredDatasetSource, setup_database() (+8 more)

### Community 48 - "instrument_economics.py"
Cohesion: 0.08
Nodes (62): Executed checks, fixing(), portfolio(), repo(), round_trip(), test_actual_repo_maturity_and_fifteen_hour_interest(), test_bond_observed_price_gain_and_loss(), test_bond_yield_quote_and_duration_not_added_to_mark() (+54 more)

### Community 49 - "30. BACKEND TESTING REQUIREMENTS"
Cohesion: 0.08
Nodes (26): 30. BACKEND TESTING REQUIREMENTS, Test 10 — Emergency borrowing, Test 11 — Payout failure, Test 12 — Normal scenario, Test 13 — High withdrawal scenario, Test 14 — Low deposit scenario, Test 15 — Settlement delay, Test 16 — Liquidity shock (+18 more)

### Community 50 - "treasury.py"
Cohesion: 0.33
Nodes (11): DecisionModel, ForecastModel, LiquiditySnapshotModel, SimulationRunModel, TransactionModel, get_current_forecast(), get_current_liquidity(), get_decisions_history() (+3 more)

### Community 51 - "test_stress_scenarios.py"
Cohesion: 0.28
Nodes (13): AdvanceRequest, PolicyPatch, flows(), new_run(), statuses(), stress(), test_delayed_deposits_arrive_later_and_none_are_lost(), test_each_event_uses_its_settings_and_ends() (+5 more)

### Community 52 - "PolicyPatch"
Cohesion: 0.14
Nodes (4): BacktestRequest, TransactionRecord, VaultPosition, test_transaction_direction_and_vault_timing_validation()

### Community 53 - "45. FRONTEND TESTING REQUIREMENTS"
Cohesion: 0.08
Nodes (25): 45. FRONTEND TESTING REQUIREMENTS, Test 10 — Simulation initialization, Test 11 — Playback advancement, Test 12 — No duplicate advancement, Test 13 — Playback pause, Test 14 — API error, Test 15 — Scenario request, Test 16 — Before/after comparison (+17 more)

### Community 54 - "test_hourly_forecasting.py"
Cohesion: 0.06
Nodes (42): Chronological Evaluation and Metrics Report, ML Forecasting Contracts and Public API, RJ-M1-09 Hourly ML forecasting and chronological evaluation, Unified Hourly Dispatch, [RJ-M1-07] Official Hourly Forecast Foundation, test_calendar_features_causal(), test_15_hour_overnight_repo_horizon(), test_24_hour_daily_cycle_horizon() (+34 more)

### Community 55 - "run_service.py"
Cohesion: 0.09
Nodes (16): TreasuryDecision, StepConflictError, advance_simulation_run(), _get_or_load_dataset(), get_simulation_decisions(), get_simulation_history(), get_simulation_snapshot(), get_simulation_transactions() (+8 more)

### Community 57 - "schemas.py"
Cohesion: 0.17
Nodes (16): get_simulation_results(), start_simulation(), update_scenario(), Decision, Forecast, ForecastBase, HealthStatus, LiquiditySnapshot (+8 more)

### Community 58 - "test_persistence.py"
Cohesion: 0.15
Nodes (20): RunScopedRepository, bond(), clean_database(), ledger(), linked(), test_additional_financial_and_source_constraints(), test_bind_types_reject_precision_or_timezone_loss(), test_cross_run_position_and_ledger_references_are_rejected() (+12 more)

### Community 59 - "reserve_juggler_v1.simulation_runs"
Cohesion: 0.24
Nodes (23): 003: four-tier persistence (storage only), reserve_juggler_v1.backtest_results, reserve_juggler_v1.bond_positions, reserve_juggler_v1.cash_accounts, reserve_juggler_v1.dataset_sources, reserve_juggler_v1.equity_positions, reserve_juggler_v1.forecasts, reserve_juggler_v1.investment_movements (+15 more)

### Community 60 - "README.md"
Cohesion: 0.40
Nodes (4): 1. Team Workstreams & Responsibilities, 2. Branching Strategy, 3. Engineering Philosophy & Guidelines, Feature Branch Lifecycle:

### Community 61 - "optimizer.py"
Cohesion: 0.10
Nodes (16): _ceil(), _fee(), _floor(), _Plan, _search(), assess(), buy(), economics() (+8 more)

### Community 62 - "Task Log"
Cohesion: 0.18
Nodes (9): API compatibility changes, Final local demo candidate: RJ-M1-16G-FINAL, Fresh measured comparison, Limits and sign-off, Natural optimizer-to-ledger trace, Running demo, Tests and browser evidence, Member 1 Progress Tracker — Reserve Juggler (+1 more)

### Community 63 - "Core runtime release checkpoints"
Cohesion: 0.25
Nodes (7): Capped financing and payout receipt v1, Confirmed publication and delayed repo convention, Core runtime release checkpoints, Final local verification and Agent 2 handoff, Snapshot projection follow-up, Verification and remaining gates, test_public_backtest_retains_fields_and_honors_requested_subset()

### Community 64 - "HourlyCashFlowBucket"
Cohesion: 0.29
Nodes (5): Core Contracts and Configuration, test_hourly_cashflow_bucket_from_observation(), test_hourly_cashflow_bucket_model(), test_ml_forecast_fallback_when_insufficient_history(), HourlyCashFlowBucket

### Community 65 - "main"
Cohesion: 0.38
Nodes (5): encode(), main(), capture_step(), row_data(), save()

### Community 66 - "pytest"
Cohesion: 0.23
Nodes (11): test_paise_are_shown_as_rupees_with_indian_grouping(), test_asset_sum_must_also_be_safe(), test_balance_sheet_validation_including_copied_model(), test_configuration_canonicalized_and_models_frozen(), test_configuration_is_exact_unambiguous_and_immutable(), test_engine_provenance_is_explicit(), test_nested_copied_state_is_not_trusted(), test_output_rejects_tampered_summary_or_history() (+3 more)

### Community 67 - "Submission hotfix — reproducible demo"
Cohesion: 0.33
Nodes (5): Limitations to disclose, Publication admission, Recovered Member 1 demo, Start with real data and backend, Submission hotfix — reproducible demo

### Community 68 - "2. Canonical Frontend Data Models"
Cohesion: 0.15
Nodes (12): 1. Overview & Architectural Scope, 2. Canonical Frontend Data Models, 3. Precision & Time Invariants, 4. Multi-Asset Treasury Decisions, 5. Strategy Arena Benchmark Contract, Emergency Overdraft, FOUR-TIER FRONTEND CONTRACT & DATA SPECIFICATION, Portfolio Aggregates (+4 more)

### Community 69 - "50. PARALLEL DEVELOPMENT RULES"
Cohesion: 0.15
Nodes (13): 50. PARALLEL DEVELOPMENT RULES, Rule 1, Rule 10, Rule 11, Rule 12, Rule 2, Rule 3, Rule 4 (+5 more)

### Community 70 - "24. DATABASE DESIGN"
Cohesion: 0.17
Nodes (12): 24. DATABASE DESIGN, Database requirements, Table 10 — backtest_results, Table 1 — simulation_runs, Table 2 — transactions, Table 3 — ledger_entries, Table 4 — vault_positions, Table 5 — vault_movements (+4 more)

### Community 71 - "42. FINAL DELIVERABLES"
Cohesion: 0.17
Nodes (12): 42. FINAL DELIVERABLES, A. Implementation summary, B. Database schema, C. Backend API documentation, D. Transaction simulator documentation, E. Ledger documentation, F. Backtesting documentation, G. Integration instructions for Member 1 (+4 more)

### Community 72 - "Reserve Juggler backend and engine integration contract"
Cohesion: 0.18
Nodes (8): Scenario, Authority and scope, Confirmed incompatibilities in the initial repository, Contract decisions requiring team review, Member 1 integration placeholder — NOT AN AGREED ENGINE CONTRACT, Reserve Juggler backend and engine integration contract, Shared financial and data conventions, Verification limits

### Community 74 - "ForecastResult"
Cohesion: 0.33
Nodes (6): [RJ-M1-03] Feature Engineering and Baseline Forecasts, rolling_mean_forecast(), seasonal_naive_forecast(), validate_forecast_inputs(), ForecastPoint, ForecastResult

### Community 75 - "31. FINANCIAL INVARIANTS"
Cohesion: 0.18
Nodes (11): 31. FINANCIAL INVARIANTS, Invariant 10 — Strategy isolation, Invariant 1 — Principal conservation, Invariant 2 — Interest accounting, Invariant 3 — No double execution, Invariant 4 — No free liquidity, Invariant 5 — Honest payout status, Invariant 6 — Accurate borrowing costs (+3 more)

### Community 76 - "json"
Cohesion: 0.11
Nodes (8): main(), test_all_financial_fields_reject_negative_values(), test_invalid_inputs(), test_json_round_trip_and_immutable_contract(), test_other_valid_recommendations(), test_public_functions_are_contract_only(), hourly_series_168(), hourly_series_168()

### Community 77 - "35. PARALLEL DEVELOPMENT RULES"
Cohesion: 0.18
Nodes (11): 35. PARALLEL DEVELOPMENT RULES, Rule 1, Rule 10, Rule 2, Rule 3, Rule 4, Rule 5, Rule 6 (+3 more)

### Community 78 - "40. JUDGE-READY TECHNICAL EXPLANATIONS"
Cohesion: 0.18
Nodes (11): 40. JUDGE-READY TECHNICAL EXPLANATIONS, Are these actual bank transactions?, How are transactions generated?, How do you compare against baselines?, How do you measure financial performance?, How do you prevent misleading results?, How does the system simulate real time?, How is a sweep executed? (+3 more)

### Community 79 - "55. REQUIRED FINAL HANDOFF"
Cohesion: 0.18
Nodes (11): 55. REQUIRED FINAL HANDOFF, A. Implementation Summary, B. Running Instructions, C. Environment Configuration, D. API Integration Summary, E. Mock Data Documentation, F. UI Screenshots, G. Testing Results (+3 more)

### Community 80 - "PENDING BACKEND MAPPINGS FOR MEMBER 2 (FASTAPI INTEGRATION)"
Cohesion: 0.18
Nodes (10): 1. Portfolio Snapshot Schema (`GET /api/v1/runs/{id}/snapshot`), 2. Source Historical Timeline & Timestamps (`GET /api/v1/runs/{id}/history`), 3. Overnight Repo 17:00 Sweep Window, 4. Multi-Asset Decisions & Execution Semantics (`GET /api/v1/runs/{id}/decisions`), 5. Price Indices & Precision Formats, 6. Overdraft Liability Schema, 7. Action Items for Member 2, Overview (+2 more)

### Community 81 - "Prototype release / RJ-M1-16 handoff"
Cohesion: 0.20
Nodes (9): Actual verification, Availability and contractual H2, Earlier 127 failures / ~$737m investigation, Limitations / Member 1 acceptance gates, Prototype release / RJ-M1-16 handoff, Real canonical optimizer-to-execution evidence, Retained seven-day NORMAL comparison, Revisions and ownership (+1 more)

### Community 82 - "49. MEMBER 3 DEVELOPMENT TIMELINE"
Cohesion: 0.20
Nodes (10): 49. MEMBER 3 DEVELOPMENT TIMELINE, HOURS 0–1 — Repository Inspection and Contract Freeze, HOURS 10–13 — Strategy Arena, HOURS 13–16 — Real Backend Integration, HOURS 16–18 — Competitive Enhancements, HOURS 18–21 — Final Integration and Testing, HOURS 1–4 — Treasury Command Center, HOURS 21–24 — Presentation and Feature Freeze (+2 more)

### Community 83 - "BacktestRequest"
Cohesion: 0.11
Nodes (7): BacktestRequest, canonical_config(), check(), make_shared_runtime_factory(), backtest(), _sanitize_json_for_config(), compare()

### Community 84 - "GRAPHIFY — MANDATORY PROJECT KNOWLEDGE GRAPH"
Cohesion: 0.22
Nodes (8): GIT MILESTONE RULE — MANDATORY, Graphify accuracy rule, GRAPHIFY — MANDATORY PROJECT KNOWLEDGE GRAPH, Important, Initial setup, Milestone examples, Project Rules and Guidelines, Regular updates

### Community 85 - "configuration_identity"
Cohesion: 0.09
Nodes (16): configuration_identity(), RunRepository, Applying and verifying migrations, Authoritative storage, Deliberate boundaries / remaining contracts, Four-tier persistence foundation (Milestone 2), Integrity and repository contract, Precision and time (+8 more)

### Community 86 - "21. STRESS SCENARIO ENGINE"
Cohesion: 0.22
Nodes (9): 21. STRESS SCENARIO ENGINE, HIGH_WITHDRAWAL, LIQUIDITY_SHOCK, LOW_DEPOSIT, Mid-run scenario application, NORMAL, Scenario implementation rule, SETTLEMENT_DELAY (+1 more)

### Community 87 - "34. MEMBER 2 DEVELOPMENT TIMELINE"
Cohesion: 0.22
Nodes (9): 34. MEMBER 2 DEVELOPMENT TIMELINE, Hours 0–1 — Contract and Repository Setup, Hours 10–14 — Backtesting and Member 1 Integration, Hours 14–18 — Advanced Metrics and Reliability, Hours 18–21 — Final Integration, Hours 1–4 — Transaction and Ledger Foundation, Hours 21–24 — Feature Freeze, Hours 4–7 — Simulation and API (+1 more)

### Community 88 - "41. DEFINITION OF DONE"
Cohesion: 0.22
Nodes (9): 41. DEFINITION OF DONE, API, Database, Evaluation, Integration, Simulation engine, Stress testing, Transaction engine (+1 more)

### Community 89 - "23. INTERACTIVE TREASURY POLICY CONTROLS"
Cohesion: 0.22
Nodes (9): 23. INTERACTIVE TREASURY POLICY CONTROLS, Early Redemption Penalty, Important requirement, Minimum Sweep Threshold, Operational Safety Buffer, Risk Percentile, Update behavior, Vault Annual Yield (+1 more)

### Community 90 - "41. LOADING, EMPTY AND ERROR STATES"
Cohesion: 0.22
Nodes (9): 41. LOADING, EMPTY AND ERROR STATES, API Error, Backend Disconnected, Initial Loading, No Backtest Results, No Forecast, No Simulation, No Transactions (+1 more)

### Community 91 - "CSV import and simulation workflow"
Cohesion: 0.29
Nodes (7): API and persistence, CSV import and simulation workflow, Fast execution implementation, File contract, Start or rebuild, Use the integrated local demo, Verification

### Community 92 - "11. TREASURY KPI CARDS"
Cohesion: 0.25
Nodes (8): 11. TREASURY KPI CARDS, A. Checking Balance, B. Required Reserve, C. Yield Vault, D. Deployable Surplus, E. Interest Earned, F. Net Financial Benefit, Formatting

### Community 93 - "51. MANDATORY DEMO EXPERIENCE"
Cohesion: 0.25
Nodes (8): 51. MANDATORY DEMO EXPERIENCE, Stage 1 — Start the Bank Simulation, Stage 2 — Show an Automatic Sweep, Stage 3 — Explain the Decision, Stage 4 — Trigger a Liquidity Shock, Stage 5 — Demonstrate the Locked Vault, Stage 6 — Show Strategy Performance, Stage 7 — Show Risk Policy Interactivity

### Community 94 - "54. FRONTEND DEFINITION OF DONE"
Cohesion: 0.25
Nodes (8): 54. FRONTEND DEFINITION OF DONE, Application setup, Integration, Liquidity Shock Lab, Quality, Simulation controls, Strategy Arena, Treasury Command Center

### Community 95 - "Reserve Juggler frontend"
Cohesion: 0.29
Nodes (7): Architecture and ownership, Environment, Repeatable demonstration, Reserve Juggler frontend, Run locally, Screens, Verification and limitations

### Community 96 - "step_simulation_hour"
Cohesion: 0.14
Nodes (6): build_four_tier_policy(), step_simulation_hour(), test_accounting_identities(), test_normal_hour_step(), test_repo_maturity(), test_repo_sweep_window()

### Community 97 - "12. TRANSACTION DISTRIBUTION MODEL"
Cohesion: 0.29
Nodes (7): 12. TRANSACTION DISTRIBUTION MODEL, Deposit distribution, Merchant settlements, Randomness, Time-of-day behavior, Transaction volume, Withdrawal distribution

### Community 98 - "23. FINANCIAL PERFORMANCE METRICS"
Cohesion: 0.29
Nodes (7): 23. FINANCIAL PERFORMANCE METRICS, Baseline comparison, Core financial metric, Liquidity metrics, Transaction metrics, Treasury activity metrics, Yield metrics

### Community 99 - "Frontend architecture"
Cohesion: 0.29
Nodes (6): Backend integration, Existing code and resulting structure, Financial display, Frontend architecture, State and requests, Visual system

### Community 100 - "Visual redesign — 17 October 2026"
Cohesion: 0.29
Nodes (6): Blur and reveal presentation, First-visit presentation, Full-screen scene update — 2026-10-18, Separate landing and working screens, Start states and CSV input, Visual redesign — 17 October 2026

### Community 101 - "21. SHOCK SCENARIO CONFIGURATION"
Cohesion: 0.29
Nodes (7): 21. SHOCK SCENARIO CONFIGURATION, A. Withdrawal Spike, B. Deposit Drop, C. Settlement Delay, D. Liquidity Shock, E. Normal Operations, Interaction

### Community 102 - "28. PERFORMANCE CHARTS"
Cohesion: 0.29
Nodes (7): 28. PERFORMANCE CHARTS, Chart A — Net Financial Benefit, Chart B — Average Idle Cash, Chart C — Reserve Breaches, Chart D — Checking Balance Over Time, Chart E — Cumulative Earned Yield, Chart F — Penalty and Emergency Costs

### Community 103 - "Deterministic frontend development model"
Cohesion: 0.29
Nodes (6): Baseline and policies, Defaults and repeatability, Deterministic frontend development model, Flows and scenarios, Integration limits, Ledger and vault terms

### Community 104 - "TransactionGenerator"
Cohesion: 0.26
Nodes (4): TransactionGenerator, test_generator_baseline_event(), test_generator_deposit_run(), test_generator_payroll_spike()

### Community 105 - "11. SYNTHETIC TRANSACTION GENERATOR"
Cohesion: 0.33
Nodes (6): 11. SYNTHETIC TRANSACTION GENERATOR, A. DEPOSIT, B. WITHDRAWAL, C. MERCHANT_SETTLEMENT, Required behavior, Required transaction fields

### Community 106 - "16. YIELD VAULT LEDGER"
Cohesion: 0.33
Nodes (6): 16. YIELD VAULT LEDGER, Creating a vault position, Interest accounting, Interest calculation, Maturity processing, Required position fields

### Community 107 - "18. EMERGENCY LIQUIDITY AND PAYOUT FAILURES"
Cohesion: 0.33
Nodes (6): 18. EMERGENCY LIQUIDITY AND PAYOUT FAILURES, Emergency borrowing configuration, Important metrics, Scenario A — Sufficient checking, Scenario B — Checking insufficient, emergency borrowing allowed, Scenario C — Funding unavailable

### Community 108 - "22. STRATEGY BACKTESTING"
Cohesion: 0.33
Nodes (6): 22. STRATEGY BACKTESTING, Critical fairness rule, Recommended implementation, Strategy A — STATIC RESERVE, Strategy B — REACTIVE RESERVE, Strategy C — RESERVE JUGGLER

### Community 109 - "26. API REQUEST AND RESPONSE EXAMPLES"
Cohesion: 0.33
Nodes (6): 26. API REQUEST AND RESPONSE EXAMPLES, A. Create Simulation, B. Advance Simulation, C. Apply Scenario, D. Treasury Snapshot, E. Backtest Result

### Community 110 - "CashFlowForecaster"
Cohesion: 0.35
Nodes (4): CashFlowForecaster, test_forecaster_baseline(), test_forecaster_with_transactions(), test_end_to_end_pipeline()

### Community 111 - "API contract gaps and frontend target"
Cohesion: 0.33
Nodes (5): API contract gaps and frontend target, Integration checkpoints, Provisional payload details, Representation gaps, Route comparison

### Community 112 - "F0 — Preserve the existing frontend"
Cohesion: 0.33
Nodes (5): Accepted requirement changes for F1 onward, Blockers before F1, F0 — Preserve the existing frontend, Preserved baseline, Verified

### Community 113 - "Frontend handoff — 17 October 2026"
Cohesion: 0.33
Nodes (5): Actual verification, Delivered, File inventory, Frontend handoff — 17 October 2026, Integration status and limits

### Community 114 - "13. CURRENT TREASURY DECISION CARD"
Cohesion: 0.33
Nodes (6): 13. CURRENT TREASURY DECISION CARD, Execution status, HOLD, LIQUIDITY_WARNING, SWEEP, WITHDRAW

### Community 115 - "19. SIMULATION STEP EXECUTION"
Cohesion: 0.40
Nodes (5): 19. SIMULATION STEP EXECUTION, Idempotency, Important financial detail, Important policy detail, Required execution sequence

### Community 116 - "37. EARLY HANDOFF TO MEMBER 1"
Cohesion: 0.40
Nodes (5): 37. EARLY HANDOFF TO MEMBER 1, Configurable policy, Execution feedback, Historical data, Treasury context

### Community 117 - "CSV input"
Cohesion: 0.40
Nodes (4): Backend integration boundary, CSV input, Hourly treasury dataset, Local mock replay

### Community 118 - "Member 1 integration status — 2026-10-18"
Cohesion: 0.40
Nodes (4): Data boundary and remaining integration, Frontend delivered, Integration gate, Member 1 integration status — 2026-10-18

### Community 119 - "25. SCREEN 3 — TREASURY STRATEGY ARENA"
Cohesion: 0.40
Nodes (5): 25. SCREEN 3 — TREASURY STRATEGY ARENA, Reactive Reserve, Reserve Juggler, Static Reserve, Strategies

### Community 120 - "38. INDEPENDENT MOCK API"
Cohesion: 0.40
Nodes (5): 38. INDEPENDENT MOCK API, Example, Important limitation, Mock backtesting, Mock requirements

### Community 121 - "15. CHECKING ACCOUNT LEDGER"
Cohesion: 0.50
Nodes (4): 15. CHECKING ACCOUNT LEDGER, Concurrency safety, Financial correctness, Required ledger entry information

### Community 122 - "17. EARLY VAULT REDEMPTION"
Cohesion: 0.50
Nodes (4): 17. EARLY VAULT REDEMPTION, Configurable parameters, Early redemption sequence, Important rule

### Community 123 - "20. INTEGRATION WITH MEMBER 1"
Cohesion: 0.50
Nodes (4): 20. INTEGRATION WITH MEMBER 1, Create a treasury adapter, Fallback implementation, Final integration

### Community 124 - "28. BACKTEST IMPLEMENTATION DETAILS"
Cohesion: 0.50
Nodes (4): 28. BACKTEST IMPLEMENTATION DETAILS, Backtesting outputs, Fair comparison, No lookahead

### Community 125 - "29. FRONTEND INTEGRATION SUPPORT"
Cohesion: 0.50
Nodes (4): 29. FRONTEND INTEGRATION SUPPORT, Early deliverable, Integration strategy, Live dashboard updates

### Community 126 - "2. PROJECT PROBLEM STATEMENT"
Cohesion: 0.50
Nodes (4): 2. PROJECT PROBLEM STATEMENT, Checking Account, Financial Problem, Yield Vault

### Community 127 - "Final built-client browser verification"
Cohesion: 0.50
Nodes (3): Actual browser actions and result, Evidence and limitations, Final built-client browser verification

### Community 128 - "12. SIMULATION STATUS AND PLAYBACK"
Cohesion: 0.50
Nodes (4): 12. SIMULATION STATUS AND PLAYBACK, Important API behavior, Playback state, Unmount behavior

### Community 129 - "14. DECISION EXPLAINABILITY PANEL"
Cohesion: 0.50
Nodes (4): 14. DECISION EXPLAINABILITY PANEL, Decision timeline, Detailed explanation, Monte Carlo mode

### Community 130 - "2. UNDERSTAND THE COMPLETE TEAM STRUCTURE"
Cohesion: 0.50
Nodes (4): 2. UNDERSTAND THE COMPLETE TEAM STRUCTURE, Member 1 — Quantitative Treasury Intelligence, Member 2 — Backend, Financial Ledger & Simulation, Member 3 — YOU

### Community 131 - "42. RESPONSIVE DESIGN"
Cohesion: 0.50
Nodes (4): 42. RESPONSIVE DESIGN, Desktop, Mobile, Tablet

### Community 132 - "47. INTEGRATION WITH MEMBER 2"
Cohesion: 0.50
Nodes (4): 47. INTEGRATION WITH MEMBER 2, Backend connection, Error handling, Integration procedure

### Community 133 - "4. FRONTEND OBJECTIVE"
Cohesion: 0.50
Nodes (4): 4. FRONTEND OBJECTIVE, Screen 1 — Treasury Command Center, Screen 2 — Liquidity Shock Lab, Screen 3 — Treasury Strategy Arena

### Community 134 - "8. VISUAL DESIGN REQUIREMENTS"
Cohesion: 0.50
Nodes (4): 8. VISUAL DESIGN REQUIREMENTS, Recommended visual direction, Typography, Visual quality

### Community 135 - "PULL_REQUEST_TEMPLATE.md"
Cohesion: 0.50
Nodes (3): 1. Workstream Area, 2. Changes Summary, 3. Verification Checklist

### Community 136 - "Repository Audit & Workstream Specification — Member 1"
Cohesion: 0.18
Nodes (10): 1. Executive Summary & Verification, 2. Repository Architecture & Component Inspection, 3. Mathematical & Quantitative Engine Placement, 4. File Ownership & Boundary Matrix, 5. Verification Commands & Test Harness, Baseline Test Results at Audit:, Chosen Location: `treasury_intelligence/` & `forecasting/`, Full Suite Run Command: (+2 more)

### Community 137 - ".compare"
Cohesion: 0.25
Nodes (3): conditions_digest(), SharedEngineUnavailable, test_failed_evaluation_without_hourly_savepoints_leaves_nothing_behind()

### Community 139 - "run_case"
Cohesion: 0.39
Nodes (5): reconcile(), run_case(), test_immediate_seventeen_repo_fill_ignores_unpublished_withdrawals(), test_post_fill_shortfall_uses_real_waterfall_and_reconciles(), test_unpublished_deposit_does_not_fund_opening_repo()

### Community 140 - "Organizer historical data foundation"
Cohesion: 0.40
Nodes (4): Current source identity, Organizer historical data foundation, Read and validate, Schema, precision, and immutability

### Community 141 - "19. RECENT TRANSACTIONS FEED"
Cohesion: 0.67
Nodes (3): 19. RECENT TRANSACTIONS FEED, Feed behavior, Important rule

### Community 142 - "3. PROJECT PROBLEM STATEMENT"
Cohesion: 0.67
Nodes (3): 3. PROJECT PROBLEM STATEMENT, Checking Account, Yield Vault

### Community 143 - "MEMBER 3 — COMPLETE DEVELOPMENT AGENT PROMPT"
Cohesion: 0.67
Nodes (3): HackForge 2026 | 24-Hour Hackathon | Developer 3 of 3, MEMBER 3 — COMPLETE DEVELOPMENT AGENT PROMPT, Reserve Juggler — React Frontend, Real-Time Treasury Dashboard, Stress Testing & Financial Analytics

### Community 154 - "Task Log"
Cohesion: 0.20
Nodes (10): [Pre-RJ-M1-10] Canonical Contract Compatibility Check, [RJ-M1-00] Repository Audit and Branch Setup, [RJ-M1-01] Quantitative Engine Contracts, [RJ-M1-02] Financial Mathematics, [RJ-M1-04] Treasury Decisions and Explanations, [RJ-M1-06] Four-Tier Contract Migration, [RJ-M1-08] Four-Tier Financial Mathematics, [RJ-M1-10] Four-Tier Liquidity Reserve and Risk (+2 more)

### Community 155 - "test_priced_reserve_runtime.py"
Cohesion: 0.48
Nodes (5): sweep(), test_all_cash_never_invests(), test_juggler_falls_back_until_there_is_enough_history(), test_juggler_prices_its_reserve_and_never_plans_to_borrow(), test_priced_reserve_ignores_flows_not_yet_published()

### Community 157 - "datetime"
Cohesion: 0.05
Nodes (16): Settings, make_shared_runtime_factory(), request_spec(), source(), main(), runtime_client(), runtime_session(), shared_factory() (+8 more)

### Community 158 - "For developers"
Cohesion: 0.50
Nodes (4): For developers, More detail, Run it without Docker, Tests

### Community 161 - "Pre-RJ-M1-10 canonical contract check"
Cohesion: 0.50
Nodes (4): Pre-RJ-M1-10 canonical contract check, Public interface differences, Safe outcome and unresolved work, Verified Git state

## Knowledge Gaps
- **6 isolated node(s):** `Historical replay (planned, NOT implemented)`, `reserve_juggler_v1.backtest_results`, `reserve_juggler_v1.forecasts`, `reserve_juggler_v1.liquidity_snapshots`, `reserve_juggler_v1.scenario_events` (+1 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1212 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **19 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Quantitative engine contract v1` connect `Quantitative engine contract v1` to `test_hourly_forecasting.py`, `Pre-RJ-M1-10 canonical contract check`, `VaultTerms`?**
  _High betweenness centrality (0.020) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `execute_hourly_step()` (e.g. with `BondPosition` and `EquityPosition`) actually correct?**
  _`execute_hourly_step()` has 8 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Historical replay (planned, NOT implemented)`, `reserve_juggler_v1.backtest_results`, `reserve_juggler_v1.forecasts` to the rest of the system?**
  _6 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `v1_contracts.py` be split into smaller, more focused modules?**
  _Cohesion score 0.125 - nodes in this community are weakly interconnected._
- **Why does `SimulationRun` connect `SimulationRun` to `v1_contracts.py`, `test_checkpoint_verification.py`, `hourly_engine.py`, `test_service.py`, `pathlib`, `treasury_adapter.py`, `reports.py`, `organizer.py`, `SharedRuntimeFactory`, `runtime.py`, `app/backtesting/__init__.py`, `runs.py`, `test_persistence.py`, `test_stress_scenarios.py`, `run_service.py`, `test_persistence.py`, `reserve_juggler_v1.simulation_runs`, `main`, `BacktestRequest`, `configuration_identity`, `step_simulation_hour`, `.compare`, `run_case`, `test_priced_reserve_runtime.py`?**
  _High betweenness centrality (0.020) - this node is a cross-community bridge._
- **Are the 56 inferred relationships involving `SimulationRun` (e.g. with `ExecutionReceiptAdapter` and `BacktestReportService`) actually correct?**
  _`SimulationRun` has 56 INFERRED edges - model-reasoned connections that need verification._
- **Should `mockEngine.js` be split into smaller, more focused modules?**
  _Cohesion score 0.07965784549585672 - nodes in this community are weakly interconnected._