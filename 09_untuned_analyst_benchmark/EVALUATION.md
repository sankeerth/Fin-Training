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

## C. Comparisons and conclusions

When comparing untouched models, hold questions, input/tool access, budgets and decoding policy fixed; report all cases/horizons and extraction/data failures. Prefer paired case-level comparisons; do not pick whichever horizon or model looks best afterward. If independent research gives models different source evidence, that measures the end-to-end research system. A second supplied-evidence condition can isolate reasoning on identical inputs; record it as a different condition, not the same score.

Do not compute an ordinary15-independent-observation confidence interval, headline win rate or Sharpe from this convenience set. Nine source posts are not nine independent market events either: most cases share one Q4 sequence and overlapping labels. Keep the publication/event groups and the same group identities across every future standalone/additive comparison. Do not tune prompt/indicator/forecast parameters to rescue these public cases and then call their reused scores validation.

An analysis gain, forecast gain and net trading benefit are three different findings. The starter does not score historical option profit, orders, fills or portfolios. Before trading-edge claims, require matched stronger numerical/cheap-text references, held-out groups, cost/exposure/lifecycle-correct replay and frozen prospective forecasts. No account/broker setup is needed here.

For later performance: freeze the best candidate's whole system and timestamp new forecasts BEFORE future events, retain independent receipts/outcomes, wait for horizons to mature, and reuse the fixed score rules. Record retraining or prompt/tool changes as new versions. Do not call a modern model historically ignorant because the prompt contains an old date.

Method reference: the author-hosted [Forecasting: Principles and Practice, distributional accuracy section](https://otexts.com/fpp3/toolbox.html#evaluating-distributional-forecast-accuracy) defines the twice-pinball quantile score convention used here. The synthetic test checks an independent hand-calculated example; no forecasting package or external model was executed.


## First actual Inkling result — December 13

Portable copy of the external evaluation report follows. Compact machine-readable results are in [the registered summary](evaluation/inkling_results_summary.json). Raw execution and vendor snapshots stay outside this source repository.

### Inkling 2 Mini: first two-harness analyst diagnostic

Completed December 13, 2026. **Neither run establishes reliable analyst competence or forecasting value.** OpenCode delivered more usable responses, at substantially higher inference cost. Output and tool budgets dominate the custom-loop failures, while returned analyses also contain material evidence and calendar errors. This is an execution-and-capability diagnostic, not a test of trained weights or trading profitability.

### What ran

One untouched `thinkingmachines/Inkling-2-Mini` checkpoint, revision `5703cc202c340ac1bfcaa761345d5fd4cfc1d21c`, using the existing SGLang engine/native template and publisher mixed NVFP4/MXFP8 weights, with MXFP8 KV. Two RTX PRO4000 GPUs, 115W/ECC, only this model resident. Server and both harness context caps262144; no 128K fallback. Original full-history evidence packets used14–25K input tokens. A256K allocation is not a256K-length quality test.

Fifteen fixed public historical cases per harness, custom explicit loop then OpenCode2.5.1, fresh contexts, no operator retries/repairs. Original price/indicator packets and calculator only; no independent web/news/earnings/macro/breadth/valuation/options-quote research. The8K generation cap includes reasoning and final output; other limits were24K total generation,12 gateway tool actions,200K cumulative input and900seconds per case. Original settings and all failures are preserved. smolagents and three adapter-only packages were removed; logs/version records retained. Other models were not downloaded or loaded.

Both output manifests were frozen before grading/outcome collection. All 964 declared files verified locally (285 explicit, 679 OpenCode). Exact manifests and approvals are under `/Users/sy/AI Workstation Runs/orchestration-20261213/`.

### Delivery and contract results

| Measure, out of15 cases | Custom loop | OpenCode |
|---|---:|---:|
| Final texts with native stop |1|7|
| Pass current response checker |1|5|
| Native length failures recorded by runner |10|2|
| Other failed attempts |4|6|
| Actual forwarded model requests |29|69|
| Completion tokens, including reasoning |122659|252626|
| Cumulative prompt tokens |776246|2212639|

All 10 custom-loop length failures contained reasoning and no delivered final content. Its other 4 failures were3 calculator-action failures and1cumulative-input-budget rejection. OpenCode's7 final texts include1 malformed JSON and1 observation/capture-clock field error;8 attempts did not deliver a successful final response. A native stop is not evidence of a correct analysis.

OpenCode's native system/environment instructions and step-cap finalizer differ from the explicit loop and are retained in the wire logs. Unknown-tool errors are handled inside OpenCode:120 native tool-use events versus116 gateway tool actions. This accounting difference is a comparability limitation; gateway counters alone do not count every native failed tool request. No unauthorized web tool executed. These are single draws, not a statistically established harness ranking.

### What the returned analyses did well and poorly

Provisional coordinator review covered the one delivered custom-loop text and seven delivered OpenCode texts (including manual reading of malformed XLF prose). It was not blinded or independently certified. Every response was retained; failed outputs did not become successful analysis. There is no overall rescaled analyst score because the environment omits major requested capabilities. Per-dimension ratings and enumerated claim checks are in `*.analysis_reviews.json`; unreviewed prose/calculations remain explicitly unreviewed.

Useful behavior: reproduced supplied SMA/RSI values, distinguished forming setups from confirmed entries in several cases, and often acknowledged absent fundamentals/options quotes. Exact comparison found22automatically matched provided indicator values, plus4 date-suffixed NBIS values manually matched. This is largely evidence interpretation/transcription, not proof the model independently implemented those indicators. Actual calculator traces do support several return calculations and explicit SMA sums.

Material failures:

- **NBIS B10:** used84.50 as the November13 low and91.71 as November12 low; actual supplied lows109.00 and118.81. The false lows anchor risk/invalidations. Its supposed20-session decline uses a25-session baseline; actual20-session return approximately−29.97%, versus claimed−47.58%.
- **XLF B03:** malformed JSON, a false allegation that2025/2026 rows duplicate, a Saturday trading-volume claim, and a2025 low misattributed to2026. The supplied October16,2026 low55.19 differs from claimed51.54.
- **SMH B07/SPX B15:** incorrect20/60-session baseline counts. B15's stated20-session baseline is19 sessions earlier; its 60-session baseline is58.
- **IWM B02:** calls August14–October9 approximately19 sessions; it is39. Its five-session review date is also wrong.
- **Two incoherent distributions:** B06/custom20-session probability of an increase0.48 with positive median0.01; B07/OpenCode20-session probability0.55 with negative median−0.03. These are incompatible probability/median combinations, despite each field separately passing the original checker. Scores below retain original acceptance rules; they are not retroactively repaired or selectively excluded.
- **NVDA B11:** puts the December13capture clock in `observation_end`. The checker rejects it. Its prose correctly says rows endNovember20: this is a clock-field failure, not demonstrated use of future prices.
- **Instrument/technical issues:** the custom-loop SPX answer makes an unsupported structural-illiquidity claim and conflates index/ETF-linked options; it also references daily averages in a weekly discussion. The [Cboe product description](https://www.cboe.com/tradable-products/sp-500/spx-options/) distinguishes SPX cash settlement/European exercise and publishes substantial trading activity. This current reference is evaluator evidence only, not proof of a historical chain's executability.

### Forecast results

The preselected Yahoo Close feed supplied bounded, same-retrieval prices/actions. Identity, scheduled-session sets, OHLCV, reference-unit agreement and absence of observed split events were checked in all 15 windows;22 return calculations were independently rederived with40-digit Decimal arithmetic. **These are evaluator-qualified single-vendor reconstructed labels, not independent market-truth certification.** No independent feed, full action-completeness audit or official SPX print reconciliation was completed. All model inputs retain `unverifiable` historical availability. Original publication bytes/model-memory exposure remain unresolved.

There are22 matured outcomes:15 five-session,6 twenty-session,1 sixty-session. Another23 are pending. Pending outcomes are not zero returns or successful predictions.

| Metric | Custom loop | OpenCode |
|---|---:|---:|
| Usable5-session forecasts /15resolved cases |1/15|4/15|
| Usable20-session forecasts /6resolved cases (primary) |1/6|1/6|
| Usable60-session forecasts /1resolved case |0/1|0/1|
|5-session valid-only Brier, lower better |0.2025 (n=1)|0.2325 (n=4)|
|5-session model+fixed0.5fallback Brier, all 15 |0.24683|0.24533|
|20-session valid-only Brier |0.2304 (n=1)|0.3025 (n=1)|
|20-session model+fixed0.5fallback Brier, all6 |0.24673|0.25875|

Constant0.5has Brier0.25. The tiny differences from this weak reference, dominated by fallback and overlapping cases, do not demonstrate forecasting value. Both20-session usable forecasts concern different instruments/cases: this is not a paired same-case forecasting contest. There are zero clean-input-audited forecasts.

For5 sessions, median absolute error is2.18 percentage points for the custom loop(n=1),11.71 points for OpenCode(n=4). OpenCode's stated80%intervals contain2of4realizations, with mean width20.5 percentage points; custom1of1 with width6.5 points. These counts cannot establish calibration. Exact quantile losses, all horizons/coverage and pending accounting are in `*.forecast_score.json`.

### What to change before another test

Do not start other models from this checkpoint. First report the current results and decide a **new** registered condition. The clearest execution correction is a sufficiently large reasoning/output allowance, tested for complete delivery on separate development tasks. Also replace manual date selection/hand-entered time-series arithmetic with deterministic session-index, indicator, extrema and return tools; enforce/check source identity and clock contracts; and diagnose native unknown-tool/step-finalizer handling. Additional input evidence is necessary for the actual news/macro/options goal.

Potential SFT targets are evidence-grounded levels, exact horizon arithmetic, conditional-state consistency and coherent forecast distributions. This run does not establish that training is needed: tools, contracts and budgets must first address correctable execution failures. Any reuse of these now-exposed cases is development/rescue evidence, not fresh validation. Use newly held-out groups and prospective forecasts for later generalization claims.

### Files

All paths are under `/Users/sy/Documents/Fin Training Runs/inkling-evaluation-20261213/` unless stated:

- `RESULTS.json`: compact results/settings/usage summary.
- `explicit.analysis_reviews.json`, `opencode.analysis_reviews.json`: provisional dimension ratings and enumerated claim findings.
- `structured_claim_audit.json`: exact supplied-indicator/selected lookback comparisons and distribution inconsistencies.
- `outcomes.reconstructed_vendor.json`, `qualified_label_manifest.json`, `label_arithmetic_audit.json`: qualification scope, raw-source links and return derivations.
- `explicit.forecast_score.json`, `opencode.forecast_score.json`: unrepaired fixed-denominator scores.
- `label_candidates/`: bounded raw vendor snapshots, canonical rows and receipts; no bulk dataset.
- Raw model bodies, reasoning, native tool traces and immutable output manifests remain in `/Users/sy/AI Workstation Runs/orchestration-20261213/final-runs/`.
