# Evaluation and backtesting protocol

## Evaluate distinct claims

| Layer | Examples | Measures |
|---|---|---|
| Expertise | Indicators, options mechanics, macro interpretation | Expert rubric, error categories, deterministic answer checks |
| Tool use and grounding | Calculate RSI with specified convention; cite an as-of filing | Numerical tolerance, citation entailment, correct tool arguments |
| Forecasting | Direction, excess return, volatility by horizon | Brier score or log loss for probabilities, calibration, rank correlation, forecast error versus simple baselines |
| Decision quality | Appropriate strategy, uncertainty, no-trade decision | Feasibility, consistency, evidence and constraint rubric |
| Portfolio economics | Full sequential historical replay | Net return, drawdown, volatility, Sharpe and Sortino with stated conventions, turnover, exposure, tail losses, capacity assumptions |
| Prospective behavior | Frozen model in paper trading | Timestamp integrity, fill reconciliation, drift, reliability and realized outcomes |

## Temporal validity

Split chronologically with rolling or expanding training windows. Purge samples whose label windows overlap evaluation boundaries; use a gap appropriate to the maximum label horizon. Group related documents, near duplicates and event episodes across splits. Fit normalizers, feature selection and data filters on training data only.

Use point-in-time universes rather than today's surviving stocks. Account for delistings, dividends, splits, revised fundamentals, release timestamps, historical calendars and market sessions. A decision after the close cannot buy at the already-known closing price unless an executable order and information timing justify it. Daily bars cannot identify whether a stop or target was touched first; use more granular data or conservative explicit assumptions.

Economic surprise requires the consensus known before the release; latest revised actuals minus an invented expectation is invalid. Missing consensus should be explicit.

## Foundation-model contamination

Historical events may already be inside the original model's pretraining. Chronological splits of our own data cannot remove that knowledge. Keep a model provenance/cutoff assessment, measure date/ticker masking and counterfactual sensitivity where appropriate, and label historical LLM performance as potentially contaminated. Masking is a diagnostic, not a cure. Prospective evaluation after checkpoint and strategy freeze is essential. Finance exam benchmarks establish knowledge, not trading edge.

## Baselines and ablations

Include cash, broad-market buy-and-hold and exposure-matched comparisons; simple trend and mean-reversion rules; a tabular numerical predictor; untouched LLM with the same tools; SFT adapter; and only then additional training variants. Compare news removed, indicators removed, macro removed and tools removed. Attribute improvement to specific changes rather than a moving system.

## Realistic economics

Model spread, slippage, commissions and fees, delayed execution, gaps, partial/rejected fills, liquidity and market-impact assumptions. For options include stale or crossed quotes, contract liquidity, adjusted deliverables, expiry, dividends, exercise/assignment, early assignment, multi-leg fills and mark-to-market conventions. Underlying stock returns cannot substitute for options P&L. Midpoint fills and zero costs are sensitivity cases, not default proof of viability.

## Statistical controls

Pre-register hypotheses and primary metrics before model selection. Preserve a final untouched test interval; evaluate it only after selection. Log all variants and failed trials to expose multiple testing. Use uncertainty estimates that respect time dependence and overlapping trades, such as time-block bootstrap; report independent decisions, not just row count. Report results by era, regime, horizon and instrument liquidity. Do not promote on win rate or a single Sharpe estimate.

## Promotion gates

Set numerical thresholds before execution, after scope is finalized. Require no unresolved temporal leakage, acceptable critical error rates, improvement over agreed baselines, robustness to costs and multiple regimes, and prospective evidence. Numeric return and risk targets remain deferred by the user. Language fluency alone never passes the gate.

## Additional options accounting and robustness checks

Vary entry-calendar phase and small expiry/exit thresholds rather than testing only one favorable rebalance schedule. Verify premium debits at entry, daily position-consistent unrealized P&L, missing-contract-quote treatment, deterministic contract tie-breaks and explicit financing assumptions. Historical last-trading date, contractual expiry and settlement date are separate; do not universally normalize them by a weekend rule. The [options_portfolio_backtester methodology](https://github.com/lambdaclass/options_portfolio_backtester/blob/master/docs/METHODOLOGY.md) and its accounting tests provide useful failure-case references, not independently reproduced performance evidence.

## Engine qualification oracles before return comparisons

A bounded engine pilot must cover missing current bars, halted/delisted instruments, splits under each raw/adjusted convention, dividends as entitlement/receivable/payment, no-trade days, fractional/rounded quantities, stale quotes, contract expiry/adjustment and simultaneous positions. Keep a separate observation/valuation fallback from permission to fill: a stale mark may be disclosed for valuation without permitting a trade at that stale price.

Compare an independently maintained cash/share/contract ledger with the engine after every transition. Reconcile equity change into market P&L, external cash flows, dividends, fees and financing. Changing a unit convention or split factor must not manufacture wealth. Raw and appropriately adjusted representations should agree economically under explicitly matched transformations. A high-level strategy benchmark or extensive repository test suite does not replace these task-specific invariants.

Static review of StockBench found a previous-price fallback in its fill map and adjustment/action-date conventions that need qualification. FinMem's inspected Test path drops the direct future record, narrowing an earlier concern. Keep both positive and negative evidence; neither observation establishes the validity of all published results.

## Adjustment-basis nuance

Back-adjusted levels can encode later corporate actions, but do not declare every use of an adjusted series leaked. A common future multiplicative factor cancels from some within-window return ratios and scale-invariant indicators. Inspect the actual computation and available factor versions. Absolute dollar screens, share sizing, option strikes/deliverables, volume comparisons and cross-source joins can fail when bases differ. Check pre/post-action windows with independent accounting; enforce the decision-time basis where required. Even scale invariance does not cure revised data, missing terminal outcomes or a survivor-only universe.

## Selection-aware economic comparison: proposed implementation contract

Register every attempted checkpoint, adapter, seed, prompt, inference/selection budget, source mixture, calibration, horizon, universe screen and trading-rule variant under a search-family ID. Record failures and exclusions with reasons; a failed run is not silently a zero-return strategy. Distinguish a preregistered confirmatory comparison from exploration. Freeze the primary hypothesis/score and final test before inspecting it; once repeatedly used for selection, a test becomes development evidence. Preserve earlier checkpoints and failed ideas in the attempt ledger.

For a comparable return panel, [Deflated Sharpe Ratio](https://davidhbailey.com/dhbpapers/deflated-sharpe.pdf) is a possible additional diagnostic for selection and nonnormality. Record per-period return conventions, sample length, moments, all trial Sharpe estimates and the independent-trial estimate. Effective trial count is uncertain for correlated adapters/rules: show sensitivity rather than choosing a favorable estimate. Keep annualization consistent. It does not validate missing fills, contamination or option-tail modeling.

[CSCV/PBO](https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf) can diagnose selection-rank instability if a complete fixed candidate return panel exists. Its complementary partitions are not a chronological deployment simulation. Preserve causal training/feature generation separately; do not fit an LLM on later observations and call a recombined earlier segment tradable. The paper discusses strong dependence, partition design and hidden/contrived trials as limitations. Treat PBO as a search-family diagnostic rather than probability of future financial loss.

[Hansen SPA](https://ssrn.com/abstract=264569) offers a benchmark-relative comparison for many candidates. Qualify [arch](https://github.com/bashtage/arch) rather than building a new statistical package by default. Inputs must be matched, finite, aligned loss sequences with a common target and preregistered weighting. For correlated stocks and overlapping horizons, specify the time/event aggregation and resampling design before using the test; iid row resampling is not a substitute. Preserve all candidate columns and common dates. A p-value is a null-tail probability under assumptions, not a posterior probability that the model has skill.

Worker acceptance for this later statistics layer: pin code/dependencies and exact test variant, benchmark, loss direction, block design/length, replications, random seed and missingness policy. Independently verify a no-signal control, planted-signal control, correlated candidates, irregular/missing dates and duplicated benchmark columns. Recompute on documented sensitivity settings without choosing a favorable result after inspection. Report confidence intervals/effect sizes beside tests, and distinguish economic gains from proper-score gains. No package, DSR, PBO or SPA result has been executed here.

## Book-derived implementation checks added during continuation

The inspected Jansen options path explicitly uses prior-quote buybacks for contracts that disappear and cash-intrinsic expiry accounting. Such assumptions can be studied as labeled research return constructions, but do not establish observed fills, physical delivery or account-capital returns. Engine comparisons must distinguish modeled/assumed/observed transitions and preserve the cash/position path under missing quotes. Compare a stale-mark valuation against the independent ledger without granting permission to trade at that value. Premium-normalized option P&L and margin/collateral-based account return are different denominators; freeze the economic comparison convention before scoring strategies.
