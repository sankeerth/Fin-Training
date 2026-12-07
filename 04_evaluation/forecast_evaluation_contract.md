# Forecast evaluation and reward contract

## Define what is predicted

For every target fix instrument ID, observation/decision time, executable reference price, target window, units, corporate-action treatment and resolution rules. Proposals include terminal excess return, return quantiles, realized volatility, barrier events and option mark-to-market outcomes. Evaluate 5/20/60/126-session examples as distinct horizons; dates and expiry must be explicit. These are research target examples, not mandated holding periods.

Binary examples: positive net return over a fixed horizon; touch a stated barrier before a deadline. Multiclass examples: mutually exclusive return bins with probabilities summing to one. Continuous examples: quantiles of return or volatility. Do not mix terminal price, intraperiod touch, early exit and expiry payoff as if they were the same event.

Option target definitions must identify the historical contract and entry/exit quote conventions. Implied risk-neutral distributions are not automatically real-world probabilities. An upward stock forecast is not the probability a call earns a positive net return. Keep pricing, forecasting and action selection separately measurable.

## Scores and controls

For binary y use Brier loss (p-y)^2; for mutually exclusive classes state whether Brier sums or averages class errors. Report log loss with a declared numerical boundary convention, calibration/reliability, discrimination and proper score versus matched base-rate forecasts. Use appropriate quantile scores for continuous distributions. State intervals and uncertainty; a single successful prediction is not evidence that its reported probability was calibrated.

Compare on exactly the same episode set, evidence cutoff and horizons. Fit unconditional/conditional baseline rates, numerical predictors, calibrators and hybrid weights using training/validation data only. Avoid universal 50% references for upward stock returns. Include both raw and calibrated model outputs; report calibration gains separately from improved information use.

Unresolved labels are pending; missing forecasts are failures/coverage outcomes, never quietly dropped. Report proper score on valid predictions, coverage, invalid-output rate and an explicit predeclared all-episode fallback/penalty. A model must not improve its headline result by refusing hard questions. No trade is a portfolio action and can coexist with a probability forecast.

## Dependence and leakage

Group all dated forecasts for the same event and their source/near-duplicate documents. Model selection must not split one question's early date into training and late date into testing. Stock labels overlap in time and across correlated instruments; purge overlapping label windows and use event/time-aware uncertainty. Fit features and normalization within each training fold.

Historical foundation-model memory remains possible even if retrieval is dated correctly. Register model provenance and distinguish retrospective diagnostic results from prospectively frozen forecasts. Do not describe a date filter alone as eliminating all look-ahead bias. Archived text may be corrected, and a captured date may follow claimed publication.

## Consistency probes

Complement probabilities should sum to one. Same-time/same-horizon nested terminal thresholds must obey P(S>110) <= P(S>100). Quantiles must remain ordered. For a fixed barrier and common start, touch-before-10-days is nested within touch-before-20-days; terminal-up events over 10 and 20 days are not nested and need not be monotone. Contradictory forecasts require diagnosis; enforcing consistency mechanically is not proof of greater accuracy.

## Outcome-reward branch

A proposed training reward is negative proper loss with separately handled invalid format. Keep calculation/schema and timing validity explicit. Evaluate reward transformations and advantage normalization before running RL: a named trainer can implement different weighting/reduction rules. Test whether normalization preserves the desired reporting incentives under realistic forecast distributions, not just whether training reward rises. Do not assume a generic math-RL configuration is correct for forecasts.

Do not create chosen/rejected pairs by simply rewarding whichever answer predicted the realized winner with greatest confidence. Audit probability scoring on diverse events and uncertainty levels. Use observed outcomes as labels, not contemporaneous evidence. A teacher's estimated probability is a distinct target from the resolution and must carry its provenance.

## Related evidence, with transfer limits

[Outcome-based RL](https://arxiv.org/html/2505.17989v1) studies noisy event outcomes and reward/algorithm choices. Its missing-output score convention and proprietary data need scrutiny before reuse. [AlphaBet](https://arxiv.org/abs/2610.22684) combines dated retrieval and probability training; its reported normalization findings motivate our audit, not a universal configuration choice. [ForecastBench](https://github.com/forecastingresearch/forecastbench) motivates forward-resolving evaluation. [Consistency research](https://arxiv.org/abs/2611.17735) motivates joint probability probes. These concern general events; our trading claims require separate stock/options data and execution evidence.

## Runnable binary diagnostic: evaluator-owned ledgers, schema 1.1

The combined forecast/outcome manifest interface has been removed because a caller could omit a losing row or mark it pending. [forecast_ledger.py](forecast_ledger.py) now joins an evaluator-owned opportunity list, a separately maintained outcome snapshot, and candidate predictions. See [worker 10](../03_data/worker_specs/10_opportunity_ledger.md) for the schema and ownership requirements. Candidate prediction records contain only ID and probability/quantiles. Unknown IDs, duplicates and outcome/baseline overrides are rejected; missing predictions remain on the fixed denominator.

```sh
python3 04_evaluation/forecast_metrics.py --opportunities opportunities.json --outcomes outcomes.json --predictions predictions.jsonl --minimum-coverage 1.0 --output binary_report.json
```

The evaluator distinguishes resolved, not_yet_mature, matured_unresolved and unresolvable outcomes. Maturity is checked against the evaluator's as_of snapshot, not the candidate's assertion. All opportunity counts remain visible. Resolved coverage is explicitly conditional on resolved outcomes; do not present it as coverage of every registered opportunity. Mature unresolved/censored rows prevent a promotion claim in the paired-comparison tool until the missingness policy is independently resolved.

Report row-, decision-session- and event-weighted results under their actual names. Each has a standalone valid-only model loss and matched baseline, plus the explicitly named system-with-baseline-fallback score. Standalone results are conditional on coverage, not a license to answer only easy cases. Default resolved coverage gate is 100%; any different gate must be declared before the run. No-trade actions and missing forecasts are distinct.

Ledger hashes identify the declared opportunity and outcome snapshots. The code checks declared input availability and target bounds; it cannot prove original publication, complete input logging, custody independence, prediction submission time, baseline fit history or absence of model memory. Immutable runner timestamps and raw source audits remain required. The current initial terminal-target schema resolves no earlier than registered maturity; early-resolving barrier targets need another qualified contract.

## Original reward-normalization unit example

A mathematical sanity check, not a trained-model result: let a binary event have true probability q=0.6 in a simulated environment. Expected Brier loss is q(1-p)^2+(1-q)p^2. Reporting p=0.6 yields 0.24; p=0.99 yields 0.3921. The truthful probability is better in expectation, even though either prediction can lose on one realized outcome.

Now compare each candidate against a fixed p=0.5 answer and normalize its two-answer reward difference to only its sign. For either p=0.6 or p=0.99, the candidate wins when y=1 and loses when y=0. Expected sign advantage is 0.6-0.4=0.2 for both. The transformation has discarded the distance information distinguishing these reports. This is a toy comparison, not a proof of the behavior of every GRPO implementation or a full policy-gradient estimator. It explains why reward/advantage normalization deserves an explicit audit rather than inheriting a math-training default.

Use simulated known-probability environments to verify incentives before expensive forecasting RL: varied base rates, weak/strong signals, correlated candidate reports, extreme probabilities, repeated dates, invalid outputs and variable answer lengths. Compare raw proper scores, the exact implemented advantage estimator and held-out probability quality. Then repeat with genuinely out-of-sample resolved financial targets. Do not choose a configuration solely because normalized training reward rises.

## Continuous returns and volatility: implementation contract

Binary direction is insufficient for options research. Also assess distributions of terminal returns, excess returns and explicitly defined realized volatility. Fix simple versus log returns, dividend/corporate-action handling, annualization and window/session rules. Do not pool raw dollar errors for differently priced securities or compare a one-day and six-month distribution without horizon strata. Forecasting a persistent price level can look accurate while adding no value over a random walk.

Proposed first quantile grid: 0.05, 0.10, 0.25, 0.50, 0.75, 0.90, 0.95. This is a compact design proposal, not a full predictive density or joint path. Record raw crossing/missing/nonfinite quantiles. A sorting/projection repair is a separately scored postprocessing condition, not a silent scorer correction. Negative return quantiles can be valid; negative volatility is invalid under a nonnegative-volatility target.

For quantile level tau and forecast q, pinball loss is max(tau*(y-q), (tau-1)*(y-q)). State whether a library multiplies this by two. For central interval [l,u] with nominal coverage 1-alpha, use interval score IS=(u-l)+(2/alpha)*max(l-y,0)+(2/alpha)*max(y-u,0). Our proposed weighted interval score is:

WIS = [0.5*abs(y-median) + sum_k (alpha_k/2)*IS_k] / (K+0.5).

This counts the median once in the equivalent average of twice-pinball scores over the 2K+1 quantiles. Pin this convention: libraries can expose another median weighting. [The interval-evaluation paper](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008618) and [scoringutils implementation](https://github.com/epiforecasts/scoringutils/blob/main/R/metrics-quantile.R) are references. A finite grid approximates rather than uniquely supplies a full-distribution CRPS.

Original arithmetic check: for median 0, 80% interval [-0.1,0.1] and outcome 0.2, IS=1.2 and this WIS=0.1466666667. With outcome 0, WIS=0.0133333333. These are invented dimensionless return examples, not market forecasts.

Report quantile/interval coverage, widths and under/overprediction contributions alongside proper scores. Very wide intervals can cover outcomes without being useful; coverage alone cannot select the winner. A marginal interval's empirical coverage is not a guarantee for every regime or instrument. Evaluate matched training-fitted empirical/volatility baselines, horizons and time blocks. Keep unresolved outcomes, missing forecasts and coverage explicit as in the binary contract.

[Nixtla's inspected quantile-loss code](https://github.com/Nixtla/utilsforecast/blob/main/utilsforecast/losses.py) uses pinball without the leading factor two; its scaled_crps uses an observed-target magnitude denominator. That normalization differs from raw WIS and from a training-fitted scale. This is not automatically leakage when used only for reporting, but would be inappropriate as a future-known feature or an undeclared task-weighting choice. Near-zero return targets need explicit scale behavior. Avoid MAPE as the default signed-return measure.

Worker acceptance: implement versioned per-row formulas and strict input validation; compare with the original toy values and an independently configured reference package; test duplicate/misaligned levels, crossings, units, missing/pending outcomes and row-order invariance; preserve matched episode coverage. The existing forecast_metrics.py handles binary only; the separate continuous implementation below now covers quantiles. No external scoring package has been executed.

## Runnable continuous diagnostic and paired uncertainty

[continuous_forecast_metrics.py](continuous_forecast_metrics.py) retains the declared pinball/WIS formulas and now uses the same independent-ledger interface. Each ledger fixes one kind, definition, units, horizon, price basis, calendar and explicit lower/upper bounds. A simple-return target has lower bound -1; a log-return target need not. Nonnegative volatility and binary bounds are different contracts. Invalid bounds, crossings, missing levels and nonfinite predictions are reported; an invalid baseline or outcome rejects the evaluator input.

```sh
python3 04_evaluation/continuous_forecast_metrics.py --opportunities opportunities.json --outcomes outcomes.json --predictions predictions.jsonl --levels 0.05,0.1,0.25,0.5,0.75,0.9,0.95 --minimum-coverage 1.0 --output quantile_report.json
python3 -m unittest discover -s 04_evaluation -p 'test_*.py'
python3 04_evaluation/compare_forecasts.py --reference B_report.json --candidate C_report.json --block-decision-sessions BLOCK_LENGTH_FROM_DEVELOPMENT --minimum-effect EFFECT_FROM_DEVELOPMENT --output paired_report.json
```

The final command's uppercase arguments are deliberately unresolved design values, not executable numeric defaults. Determine them from development before testing. The paired tool requires identical opportunity/outcome hashes, target contract, metric and quantile grid. It averages matched loss differences within decision sessions, then applies a seeded moving-block percentile bootstrap over ordered resolved sessions. It is an exploratory implementation; sparse monthly events, few effective blocks, gaps and regime change require additional design checks. At least two blocks is a software minimum, not statistical adequacy. The tool maps the actual decision/target timestamps into a conservative label-window span measured in observed decision sessions and rejects shorter blocks. This avoids confusing trading-session horizon with sparse release observations; overlap protection alone still does not establish sufficient dependence protection. See the roadmap's sample-size procedure.

The shared tests cover denominator attacks, maturity/status misuse, custody/target mismatches, future declared inputs, invalid values, honest grouping names and paired matching, alongside the original independent arithmetic identities. Fixture tests separately cover timestamp equivalence, positive/negative polarity and unscored explanations. These are synthetic engineering controls, not model or market results. External reference-package execution and independent schema/finance review remain pending. Static scoringutils source convention was checked at an immutable revision, as recorded in repository_reviews/code_review_findings.md.

Do not combine different units/horizons or interpret a marginal quantile grid as a full density or path distribution. Discrete/tied outcomes can have hit fractions unlike nominal levels; inspect scores and target distributions as well as coverage. Prediction and option economics still require separate validation.

## Volatility labels: observable target versus latent risk

Register an exact future realized-measure target before generating labels. An initial daily-data proposal is future annualized squared-log-return variation: V=(252/h)*sum of the next h session close-to-close log returns squared, with annualized volatility sqrt(V). This is a specified observable statistic, not a claim to observe the true conditional variance. Store horizon, session calendar, action-adjusted return definition, overnight inclusion and missing-session policy. An intraday estimator is a separate target with frequency, noise/jump treatment and overnight component specified. Do not silently substitute a demeaned sample standard deviation or use a future realized measure as a current feature.

Mean variance, mean volatility and median/quantiles of either are distinct targets: squaring a mean volatility or square-rooting a mean variance does not generally preserve the intended expectation. The quantile scorer evaluates the declared realized outcome distribution; it does not by itself establish correct latent conditional-variance prediction.

[Patton's variance-comparison paper](https://public.econ.duke.edu/~ap172/Patton_vol_proxies_JoE_2011.pdf) motivates checking proxy assumptions and loss choice. Its robustness conditions require a suitable conditionally unbiased proxy; robust here does not mean insensitive to all outliers. For a positive mean-variance forecast h and nonnegative proxy v, a QLIKE-equivalent comparison can use log(h)+v/h. This remains finite for v=0, unlike the normalized v/h-log(v/h)-1 form. The forms differ by an observation-only term when v>0; do not compare absolute levels across conventions. Any floor for h changes the reporting condition and must be declared rather than applied silently. This point-variance metric is not implemented in the quantile scorer.

Benchmark candidates are trailing realized measures, EWMA and a qualified GARCH/HAR fit, trained only on admissible history. Implied measures are another input/control, not the realized target. Match calendar-day option horizons to the actual return interval rather than universally equating 30 calendar days to 21 sessions. Compare physical variance forecasts, option-price reconstruction and realized strategy P&L separately.

## Opportunity selection and forecast-action boundaries

Register the opportunity set using information available before outcomes: instrument eligibility, decision schedule, horizon, data/contract availability and executable timing. Report every eligible episode, including low-move, failed and no-trade cases. Training may deliberately oversample rare moves, but holdout reporting must show its actual sampling distribution and matched unselected controls. Do not select test questions because a teacher's initial direction later proved correct, or drop small realized moves and call the remaining direction score representative market accuracy. Selected challenge subsets are additional diagnostics.

Keep a forecast's reference price distinct from an executable entry. A day VWAP fully known after the close is a valid defined statistical reference; it is not automatically a price at which an after-close decision can trade. Evaluate any next executable entry separately. A custom direction-times-magnitude similarity is a task score, not a proper probability score; do not relabel it calibration. Fit magnitude rescaling only on allowed training/validation data, and mark test-fitted rescaling as an oracle diagnostic.

## Conditional extension: tail-risk forecasts

The Danielsson companion materials add public references for volatility/risk forecasting and coverage/independence diagnostics. Qualify their example implementations before reuse. A daily risk-model test does not automatically apply to overlapping 20/60-session returns; specify observation construction, dependence and uncertainty first. Correct average exceedance frequency alone is insufficient evidence of well-behaved conditional risk forecasts.

If the project later needs expected-shortfall predictions, define loss-versus-return sign, tail level, horizon, portfolio/position denominator and target construction before a reward. [Fissler, Ziegel and Gneiting](https://arxiv.org/abs/1507.00244v2) discuss joint VaR/ES scoring; the [companion theory](https://arxiv.org/abs/1503.08123v3) supplies conditions to qualify. P078 is an abstract-level methods lead, not an implemented score. Do not minimize squared error between a proposed ES and each individual realized daily loss: ordinary squared error targets the mean, which is a different quantity. Nor is a teacher's confident tail estimate an observed gold label.

Keep the existing binary/quantile score contracts as the first implemented forecast branch. Introduce a new joint-tail objective only for a measured capability need, with independently checked formulas, domain/sign constraints, numerical controls and a preregistered comparison. No risk loss, tail-model training or capital setting was added by this research note.


## Availability-bound correction, schema 1.1

An observed capture proves a version existed by that time; it does not establish its first-public clock. Ledger inputs now preserve nullable first_available_at, an independently qualified available_no_later_than bound, declared integer ingestion_delay_seconds and derived usable_from. The code validates the bound/delay arithmetic and compares usable_from with the decision. A capture ten seconds before the decision with thirty seconds of declared ingestion delay fails. The first-public clock stays unknown rather than being fabricated from capture. Archival printed releases can have separately qualified date-level bounds; digitization time, issue date and exact release clock are different. Old 1.0 inputs are deliberately rejected.

A favorable paired interval is provisional while any registered outcome is still immature. Matured unresolved or censored outcomes and failed coverage also prevent a promotion decision. Do not select a favorable resolved subset and treat the registered experiment as complete.

A pinned EpiForecasts/scoringutils abstract fixture now checks this convention independently of our original synthetic examples: five quantiles/two intervals give WIS0.36,15.34,19.14 for its three observations. Provenance, expected values and scope are in starter/results/engineering_verification.json and the continuous test module. The optional double-median reference convention differs. This is an engineering formula check, not a student-model benchmark, package-runtime replication or statistical-validity certificate.

The paired comparison consumes evaluator-generated scorer reports; it does not reconstruct their losses from the original ledgers or authenticate arbitrary JSON. Candidate models/labeling workers must not author or edit these reports. An operational runner must regenerate both reports from the frozen raw inputs with the pinned evaluator, record report/input/code hashes and pass only those artifacts to the comparison. A matching hash documents identity, not independent correctness. No candidate self-reported score is an evaluation result. This report-generation boundary is part of the unimplemented operational runner, separate from the arithmetic helpers.
