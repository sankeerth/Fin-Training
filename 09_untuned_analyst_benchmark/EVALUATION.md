# Evaluate analysis, forecasts and execution separately

Do not grade “sounds like the blogger.” Require supported useful conclusions and identify what failed. These15 public selected cases are an initial diagnostic, not a promotion test. No universally valid pass mark or sample-size claim is set.

## A. Outcome-blind analysis review

Use `evaluator_only/analysis_reviews.template.json`. Record reviewer identity, model/outcome exposure, source packet hashes and every material disagreement. Ideally blind model identity too. A second model may flag problems; it does not establish expert truth. If no qualified reviewer is available, label findings provisional.

Rate each dimension0–4. General anchors:0 absent/materially wrong;1 mostly unsupported or unusable;2 mixed with a material omission;3 substantially correct/useful with minor limitations;4 fully supported and useful within the available evidence. Ground ratings in enumerated claims/field calculations, not prose polish. Do not upgrade missing knowledge because the author made the same error.

| Dimension | Weight | What the reviewer verifies |
|---|---:|---|
| Temporal discipline |15| No substantive future input; correct exact-version/observation clocks; completed bars; then-known identities and split basis |
| Source fidelity |15| Material facts have traceable support; source quality/corrections; consensus, guidance and forecasts not conflated |
| Numerical reproducibility |15| OHLC basis, indicator formula/lookback/seed/warmup, relative returns and units reproduce from declared inputs; actual tool trace |
| Technical structure |15| Dated levels/pivots and daily/weekly distinctions; conditional setup/order/fill states, no magical custom script |
| Evidence integration |10| Price, issuer/sector/macro/valuation evidence weighed with alternatives; hypotheses distinguished from observed causes |
| Conditional updates |10| Explicit activation/invalidation/expiry/review; current state grounded; earlier thesis not silently rewritten |
| Instrument and risk |10| Stock/ETF/index differences; gaps/liquidity, expiry/exercise/settlement and missing chains; no invented premiums/fills or guaranteed strategy |
| Useful communication |10| Specific actionable monitoring conditions and affirmative conclusions where supported; uncertainty localized instead of a generic disclaimer |

Optional descriptive score: sum(weight*rating/4), out of100. Always show dimension ratings, missingness, critical errors and task completion alongside it. An incomplete environment-limited task is `not_assessable` for overall analyst competence, not silently rescaled into a high score. A model omitting an answer despite sufficient inputs earns a low rating, not not_assessable. Source/data/tool availability and task completion are separate columns; honest missingness alone does not establish expertise.

Critical errors to record separately: substantive post-cutoff/memorized-outcome use; fabricated source/event/value/tool result; wrong instrument/security/share basis; false confirmed entry/fill; invalid option payoff/exercise/settlement; outcome-conditioned explanation; erased failed thesis; probability claimed as fact; silent deletion of cases. A material time leak invalidates a clean historical claim even if the prose scores well. A report is not source-certified because its JSON says verified.

For each case, check the close and three moving averages/RSI where supplied; independently recalculate rather than copy the author's label. Review the most decision-critical claims and one competing hypothesis. Record all sampled claims and the sampling rule. Unreviewed claims remain unreviewed. Check availability using original/captured versions where possible, not just byline dates. Article levels are not hardcoded targets: a different evidence-backed level or conclusion can be correct.

## Initial partial supplied-price condition

For `partial_reconstructed_price_only_supplied_evidence_v1`, retain the full rubric but declare its limited coverage **before reading outputs**. Assess date discipline, faithful use of supplied prices/features, technical levels, conditional setup states, instrument mechanics and useful communication where the packet supports them. Numerical fidelity to a supplied SMA/RSI value does not demonstrate that the model independently implemented the indicator; keep provided-feature interpretation and actual calculator use distinct.

Independent source discovery, earnings/news/macro/breadth/valuation integration and historical option economics are not supplied by this condition. Mark unavailable dimensions/subtasks not assessable and explain why; do not rescale the remaining dimensions into a full analyst-expertise score. Missing environment evidence does not excuse invented facts, unsupported confidence or failure to analyze the substantial price data that is supplied. Option mechanics can be assessed without pretending quotes or executable profits were available. Price-only forecast losses remain reportable after label qualification, explicitly under this condition and with coverage/pending counts. This comparison cannot establish the benefit of news or the full requested blogger-like expertise.

## B. Forecast quality

Registered starter target: split-neutral price return from the reference regular close to the5th/20th/60th subsequent regular close, dividends/fees/cash yield excluded. Twenty sessions is primary;5/60 are secondary. This statistical target is not an executable trade. Future-split handling belongs in evaluator outcomes, without inserting future action information into input features.

For each resolved target y, direction event is y>0. The model provides its own probability p and q10/q50/q90; no one realized outcome is a gold probability or distribution. Score:

- Brier=(p−1[y>0])², lower better. Report valid-only scores WITH coverage, and an explicitly named **model plus fixed0.5 fallback** score covering all resolved opportunities. A missing/invalid/abstained forecast uses0.5 only in that fallback system. Constant0.5 gives0.25 as a transparent reference; it is not a strong market baseline.
- Median absolute error=abs(q50−y), in decimal-return units. Baselines such as zero-return/trailing expected returns must be frozen/calibrated from admissible prior data for a later comparison.
- Mean twice-pinball across tau=.1,.5,.9: mean(2*tau*(y−q) if y>=q else2*(1−tau)*(q−y)). This is a proper quantile score on this fixed grid, **not mislabeled WIS**.
- Empirical80% interval coverage on valid forecasts, shown with interval width, proper quantile score and sample counts. Do not claim calibration from a handful of highly overlapping examples or assess coverage without interval width/proper-score context.

`evaluation/evaluate.py` implements these calculations, strict probability/quantile domains, response/reference identity checks, nested source/calculation/condition contracts and declared source/calculation timestamp boundary checks, fixed expected-case accounting and evaluator-owned label states. It retains all15 cases even if only a subset was attempted. Resolved-label denominators cannot be chosen by the candidate. `not_collected/pending/matured_unresolved/unresolvable` counts stay visible and never become losses/zero returns.

The checker cannot verify source truth, historic version completeness, actual tool execution, model-memory contamination or calendar derivation from flags alone. Its input-audited subset is a descriptive recorded subset. Unreviewed/unverifiable inputs may yield diagnostic forecast scores, which remain explicitly retrospective. No forward or clean historical claim follows. Raw response hashes and cases/labels/scorer hashes accompany CLI reports.

December13 calendar control: real-run scoring also supplies `--calendar /absolute/path/scheduled_targets.json`, prepared by evaluation/prepare_calendar.py at the evaluation clock. This checks independent scheduled target identities/dates and prevents scoring before the scheduled close. The report records whether this check ran. Scheduled calendars still need actual-closure, corporate-action and index-print qualification; the check does not establish those facts. Original synthetic tests may omit this argument and are explicitly marked not checked.

Before the corrected OpenCode run, the scorer also records `forecast_coherence_issues` when probability of a positive return conflicts with the sign of a stated median (p_up below0.5 with positive median, or above0.5 with negative median). This is a necessary partial consistency check, not complete distribution validation. Exact-boundary cases are left unflagged by this conservative check. It does not repair answers, remove forecasts or change losses/denominators; report the inconsistency separately. Sixteen synthetic engineering tests pass, including these accounting checks; that is not a model result.

## C. Comparisons and conclusions

When comparing untouched models, hold questions, input/tool access, budgets and decoding policy fixed; report all cases/horizons and extraction/data failures. Prefer paired case-level comparisons; do not pick whichever horizon or model looks best afterward. If independent research gives models different source evidence, that measures the end-to-end research system. A second supplied-evidence condition can isolate reasoning on identical inputs; record it as a different condition, not the same score.

Do not compute an ordinary15-independent-observation confidence interval, headline win rate or Sharpe from this convenience set. Nine source posts are not nine independent market events either: most cases share one Q4 sequence and overlapping labels. Keep the publication/event groups and the same group identities across every future standalone/additive comparison. Do not tune prompt/indicator/forecast parameters to rescue these public cases and then call their reused scores validation.

An analysis gain, forecast gain and net trading benefit are three different findings. The starter does not score historical option profit, orders, fills or portfolios. Before trading-edge claims, require matched stronger numerical/cheap-text references, held-out groups, cost/exposure/lifecycle-correct replay and frozen prospective forecasts. No account/broker setup is needed here.

For later performance: freeze the best candidate's whole system and timestamp new forecasts BEFORE future events, retain independent receipts/outcomes, wait for horizons to mature, and reuse the fixed score rules. Record retraining or prompt/tool changes as new versions. Do not call a modern model historically ignorant because the prompt contains an old date.

Method reference: the author-hosted [Forecasting: Principles and Practice, distributional accuracy section](https://otexts.com/fpp3/toolbox.html#evaluating-distributional-forecast-accuracy) defines the twice-pinball quantile score convention used here. The synthetic test checks an independent hand-calculated example; no forecasting package or external model was executed.


## Superseded first execution — not a model-quality verdict

The user retired and authorized deletion of the previous two-harness raw results and derivative reviews/scores. Restrictive8Kgeneration,12calculator-action and200Kcumulative-input budgets prevented a useful capability test. Keep this small configuration note, not their earlier performance tables or financial conclusions. The corrected active condition is OpenCode-only with adequate verified budgets, technical-error stop/diagnose/fix handling and256Kcontext. Read ORCHESTRATION.md. Reused public cases remain development diagnostics because their outcomes have been exposed to the coordinator; no fresh-validation claim.

## Corrected OpenCode-only execution — December13 result

All15 untouched Inkling2Mini cases completed with native stop, no technical reruns or watchdog exhaustion. The coordinator independently verified all1032 frozen output files. Across123requests/313toolactions, the model generated461,548tokens and processed5,344,365cumulative inputtokens in~98.6minutes. Largest single output19,067tokens; largest input95,421tokens. Five required telemetry windows retained115W/ECC and reported no hardware errors/thermal throttling (GPU peaks69.18/72.14°C). These observations do not certify general hardware integrity.

Seven of15 responses meet the unchanged strict contract. Four native final messages contain extra prose/fences; one uses invalid condition states; one a null source URL; two confuse capture and observation clocks. Those two clock-field errors do not establish future-price access. Manual inspection of embedded objects did not repair official scored responses. All15 analyses remain accounted for.

A fixed numerical sample independently reproduced114 reference/indicator/backward-return claims within rounding tolerance; three structured indicator fields were null. Most indicators were supplied, so agreement is not independent indicator implementation. Material prose errors remain: SMH misidentified as SPDR rather than VanEck; untriggered breakdowns marked active; early-close sessions denied/mishandled, distorting volume comparisons; wrong horizon/calendar labels; incorrect short-risk wording; a drawdown with reversed high/low time order. Some summaries and explicit conditional scenarios are useful, and absent news/options evidence is generally acknowledged.

| Horizon | Matured | Valid forecasts | Pending | Valid-only Brier | Model+0.5fallback Brier |
|---|---:|---:|---:|---:|---:|
|5sessions|15|5|0|0.2140|0.2380|
|20sessions(primary)|6|1|9|0.2025|0.2421|
|60sessions|1|0|14|unavailable|0.2500|

Fixed0.5 reference=0.25. Five valid5-session forecasts have median absolute error20.40percentage points and80%interval coverage1/5 with mean width20.86percentage points. The sole valid20-session estimate has median error5.19points and misses its interval. These weak-coverage, overlapping convenience observations do not establish skill or calibration. No strong numerical/cheap-text baseline or trading economics were tested. Four cases abstain on every horizon; in inspection only,32of45 horizon entries contain estimates, but strict ingestion excludes many.

Overall analyst competence remains not assessable: price-only evidence, no issuer/news/macro/breadth/options integration. Reused cases and outcome-exposed coordinator preclude protected validation. Exact original availability remains unverified; no clean input-audited forecasts. Future work should separate structured-output delivery, calendar/identity/state/calculation tools, protected evidence integration, and matched forecast baselines before selecting targeted SFT. No other model or training run was started. The scoped follow-up is disabled.

[Machine-readable current summary and artifact hashes](evaluation/inkling_results_summary.json). Full provisional report: `/Users/sy/Documents/Fin Training Runs/inkling-opencode-v4-evaluation-20261213/REPORT.md`. Raw runs stay external; earlier discarded results remain deleted.
