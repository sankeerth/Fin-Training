# Ordered research-to-training runbook

Updated December 6, 2026 after external review. This is the active execution order. The source catalogs and conditional experiment register remain references, not a queue of mandatory jobs. No data preparation or model run is claimed complete.

The analyst module’s [six-step delivery checklist](../07_research/secondorderalpha/training_and_evaluation.md#six-step-delivery-plan-and-remaining-work) maps its current artifacts, remaining tasks and exit evidence onto these gates. It does not authorize training before measured failures and accepted data.

## 1. Repair and lock the measurement harness — engineering implemented

Use evaluator-owned opportunity and outcome ledgers, separate from candidate predictions. Run `python3 -m unittest discover -s 04_evaluation -p 'test_*.py'`. Preserve ledger hashes and all missing/invalid/censored counts. The new scorer interface deliberately rejects the earlier combined, candidate-controlled manifest. Review its [contract](../04_evaluation/forecast_evaluation_contract.md) and [ledger worker specification](../03_data/worker_specs/10_opportunity_ledger.md).

The public development starter is a debugging set, not a safety, reasoning or promotion benchmark. Structured fields, explanation review and forecast quality are separate. Original applied questions and positive/negative counterexamples are needed; copying book exercises is not independent evaluation. No fixed five-per-family or 170-case quota applies.

## 2. Qualify a bounded untuned forecasting comparison — proposed design, registration incomplete

Proposed first design: one liquid US ETF, one source family of scheduled official macro releases, one 20-session horizon, and a fixed after-release decision schedule. SPY and BLS employment releases are provisional execution defaults, not permanent scope restrictions. Verify coverage and instrument inception before fixing dates. Longer horizons, individual stocks, indexes and options stay registered for later stages. Use all scheduled eligible events, including uneventful releases; eligibility must not depend on subsequent returns or text-extraction success.

Define the target as 20-session close-to-close total return from the next regular-session close after the release. This is a statistical reference, not an assumption that an after-close recommendation filled at that close. Pick exact adjustment, dividend and session conventions before construction. The evaluator retains an independent outcome store. The pilot tests a statistical forecast, not executable option profit. This ETF/macro choice is a tractable pipeline proposal, not evidence of a likely trading signal. Before final test registration, the development report must explain what additional information C could supply beyond the stronger B parser. If the slice contains no meaningful incremental text information, choose a better-motivated source/target experiment from a small preregistered development shortlist; do not mine final-test returns or conclude that all financial specialization fails. Preserve the original unsuccessful development result.

The decision clock and market information set must be aligned before registration. An intraday decision needs a qualified contemporaneous price/response feature shared by all arms; yesterday's close alone would weaken the market comparator after a major morning release. If only completed daily bars qualify, choose an explicitly documented after-close design and revise its reference/target convention before freezing it. Do not silently change the target during acquisition. Record each reference price/time separately from the later target endpoint, and never call either a guaranteed fill. The two early BLS captures qualify a text-availability question; they do not lock a10AM decision or solve this market-data requirement.

Three nested arms use the same training/validation/test events, numerical estimator class, tuning budget, data cutoff and target:

| Arm | Features | Question |
|---|---|---|
| A | Fixed past-only return/volatility/calendar features | What does a simple numerical model accomplish? |
| B | A plus one development-selected cheap text representation/change features and reliably parsed release values | Does text help without an LLM? |
| C | B plus schema-constrained fields extracted from the same text by a frozen untouched instruction checkpoint | Does LLM interpretation add information beyond B? |

Fit the common numerical estimator on training origins only; keep feature dimension/regularization and tuning effort controlled. A ridge-type point/quantile estimator or regularized classifier is a proposal to select on development, not a chosen implementation. Main target/metric must be selected before the final test; suggested continuous primary is WIS with a fixed seven-quantile grid. A binary positive-return Brier comparison is a separate secondary target, not an interchangeable winner. No universal 50% baseline.

On development, choose a bounded cheap text representation for B: a predeclared dictionary/change encoding or a regularized train-fitted word/ngram TF-IDF representation, alongside parsed release values. Do not make C compete only with a token count when ordinary lexical features would answer the question. Cap vocabulary/dimension and selection attempts for the sparse event sample; this is a choice within B, not a new primary experiment. Fit vocabulary, IDF and every selector on the training portion of each temporal split, never the final test.

Primary comparator is C versus B. Include readily available source numbers in B through a qualified cheap parser; do not manufacture an LLM advantage by withholding them. Worker 10 fixes the feature schema and failure accounting. A versus B diagnoses cheap text value. Directly prompted LLM probabilities are secondary diagnostics; do not tune them into another primary arm. Use the same allowable evidence. For historical episodes before a qualified model-artifact bound, memory exposure keeps results diagnostic; a later interval needs the separate timeline audit in step3.

Required controls: no text; wrong-event text matched for length/style; ticker/date-masked copies; shuffled training outcomes only; synthetic future-input injection; selective missing-prediction attack. Masking is a contamination diagnostic, not a cure. Never shuffle the final test labels and call the resulting score a training result. Keep extraction failure counts and an explicit missing-feature policy, with no event deletion.

### Development task choice: test a useful language contribution

The first macro/ETF slice is a pipeline and information-value diagnostic. Most headline BLS numbers are cheaply parseable; a correct extraction alone need not add forecasting value. Do not turn this narrow task into the only definition of a financial expert. If development shows no plausible extra information for C, use this bounded alternative shortlist before final registration:

| Candidate evidence task | Plausible language contribution beyond B | Additional qualification needed |
|---|---|---|
| BLS release and its admissible prior version | Correctly attribute cross-survey explanations, revisions and stated composition changes | Version pairs; strong deterministic number/diff parser; no inferred causal story as factual gold |
| Issuer earnings release plus prior issuer guidance | Identify changes in conditional guidance, stated business drivers and conflicting qualifications | Original issuer/accession versions and release clocks; company identities/actions and matched stock labels; prior issuer guidance is not analyst consensus |
| FOMC statement plus admissible previous statement | Distinguish conditional policy-language changes and attributed risks | Era-specific statement/calendar timing and completed market windows; no retrospectively normalized USMPD factor as a then-known feature |

These are alternatives, not three new active experiments or an acquisition mandate. Record the development task choices and reasons, including negative results. Select for a defensible information question and source feasibility; do not search sealed return scores for a winning task. Each newly selected task gets its own target contract, eligibility, budget and final-test registration. A dense daily reuse of one release does not create independent events.

## 3. Freeze inference and model timelines — mandatory before a run

Fill the [model timeline and memory table](../02_models/model_selection.md). Untouched means no project-specific finance adaptation, not an untrained foundation model. Include one smaller same-family checkpoint and the provisional approximately 8B checkpoint if they can be compared fairly. Add one larger or different-family inference control only if it could change the deployment/training decision. This is not permission to train several models.

Separate advertised base cutoff, later instruction/teacher exposure, checkpoint release/freeze, prompt/retrieval availability, label maturity and final test date. For events before a qualified artifact-existence bound, unknown exposure prevents clean out-of-sample claims. A separately qualified public-artifact bound can support a later historical interval without revealing the exact internal cutoff; the whole system and data still need their chronology audit. Pin numerical estimator, feature schema and any teacher/translator too. Freeze the whole system for forward logging, then allow outcomes to mature. Refitting on all mature history creates a new version that must be logged/tested separately. Chronological controls are evaluation instruments, not a requirement to keep the eventual specialist ignorant of modern markets.

## 4. Set comparison thresholds and sample size on development — unresolved until data exists

Use paired per-session score differences, not a generic hit-rate power calculation. Predeclare minimum worthwhile absolute WIS/Brier reduction (chosen for useful precision/cost, not just below the observed development gain), maximum acceptable critical error rate, coverage (default 100% resolved forecasts), block method/length, horizon, stop date, missing-session/censoring treatment and maximum model-selection attempts. Do not invent universal economics or hardware thresholds.

Before the final pilot freeze, use separate training/development origins for source QA, numerical fitting and a small untuned feature/forecast development run. These are development observations, not final-test evidence. No LLM adaptation is needed to estimate paired losses. Lock the final schema, thresholds and stop rule afterward; do not reuse the development origins as the final test.

On development only, estimate score variance and temporal dependence, inspect rolling means and regime sensitivity, then simulate/resample paired differences under the proposed effect and calendar. Map each actual label interval onto the observed decision origins and require blocks covering that overlap span; assess longer blocks where event dependence persists. Do not equate twenty trading sessions with twenty monthly release observations. Account for the much smaller effective sample, nonstationarity and monthly-event sparsity. A rough planning expression `n ≈ (z_alpha + z_power)^2 * long_run_variance / effect^2` is a sensitivity calculation, not a guarantee. Use attainable calendar time as a constraint. Do not infer equality from a wide interval.

The implemented moving-block percentile comparison is an exploratory tool, not a fully validated inferential method or a sample-size estimator. It resamples ordered resolved decision sessions, computes the observed label-window span in those same units, and rejects shorter blocks. Monthly events are not equivalent to daily decisions, and gaps still matter. For a sparse event pilot, validate an event/calendar-aware design before using its interval for promotion. Longer-horizon results may remain inconclusive; retain them as pending instead of projecting the short-horizon result.

## 5. Run an applied financial competence diagnostic alongside the pilot

Use original tasks grounded in checked formulas or explicit source spans: indicator warmup and timing; expiry and pre-expiry option cash flows; index versus ETF settlement; macro first-print/revision interpretation; source sufficiency; and valid tool arguments. Measure task correctness, source use and critical errors separately. Include matched sufficient/insufficient evidence cases. Student answers must not receive curator judgments or answer keys.

Only automatically verifiable numerical/source-entailment claims can enter accepted gold without qualified independent judgment. Defer discretionary strategy preferences and unsupported economic rankings. A second model can flag disagreement, not establish truth. No assumption that expert reviewers already exist. A teacher model may generate candidates later; identify its exact artifact/terms before any calls. A separate stronger inference reference can estimate a practical ceiling, not ground truth.

## 6. Training gate — conditional, not an automatic next step

Require a specific repeatable and correctable failure from the baseline/diagnostic, accepted corrective data, measured training fit and a fresh held-out comparison. Verified SFT is the first proposed intervention. If C improves forecasting but extraction is the bottleneck, train that extraction behavior and retest the complete system. A mechanics/tool failure can justify bounded SFT independently of whether this particular macro-text forecasting pilot succeeds. Failure of C does not prove that all financial post-training is useless.

Books and courses support original checked lessons for these failures. Dated news/filings are evidence, past prices are inputs and future prices are labels. Broad source coverage is an inventory, not an instruction to concatenate all sources into weights. CPT, DPO, rewards, distillation, learned retrieval, simulators and compaction remain parked until simpler interventions have measured results.

## 7. Later economic and long-horizon evidence

A forecasting improvement is not trading edge. Options require separately qualified chains, contract lifecycle, settlement/exercise and fills. Compare physical variance forecasts with trailing/EWMA estimates and current implied variance only under matched target units/horizons. Implied minus subsequent realized variance is an ex-post diagnostic, never a contemporaneous feature. Costs, exposure, funded capital and corporate actions must be validated before account-return claims.

Keep stocks/ETFs/indexes, days-to-months horizons and common options strategies in scope. Start prospective logging only after a whole-system freeze; no brokerage setup is needed in this planning phase. The [forward plan](../06_paper_trading/paper_trading_plan.md) distinguishes a broker-free forecast log, runner deadlines and independently witnessed receipts from later simulated orders/fills.

## Two gates and present blockers

**Ready for a registered untuned comparison:** an accepted small source/version sample; locked eligibility/outcome/maturity rules and custodians; scorer regression tests; declared primary comparator, effect/uncertainty/stop rules; and filled timelines for all models actually used. Engineering code exists, but qualified inputs, timeline evidence and development-derived statistical settings remain unfilled. No pilot-readiness claim.

**Ready for training:** a measured correctable failure; accepted corrective examples; a candidate fitting measured resources; and an independently held-out comparison. Teacher selection and discretionary judgment labels can remain deferred while numerical/source-backed diagnostic work proceeds.

Active experiment scope: E001 (untuned capability), the untuned portion of E009 (forecast pilot), and E002 only after its training gate. The other experiments are parked, not abandoned. Targeted source research may continue when it closes an explicit pilot, diagnostic or later high-priority data gap; more catalog rows alone are not progress.

## Keep dependencies local to the decision they affect

A small source/engineering development run is distinct from a registered final comparison. It may establish extraction feasibility, numerical behavior and attainable variance before effect/power settings are frozen. It cannot produce a promotion or trading-edge claim. The two readiness gates above concern the registered comparison and actual training.

| Unresolved issue | What may still proceed | What it blocks |
|---|---|---|
| Complete Yahoo history or every book/source not qualified | Untouched mechanics/source-entailment diagnostic from original checked packets | A claim of archive completeness or training on unqualified material |
| Historical option chains/assignment paths incomplete | Defined synthetic payoffs, units, supplied-chain interpretation and tool checks | Historical executable option-return claims |
| SEC timestamp corrections/dissemination unresolved | BLS source qualification and nonhistorical financial calculations | Dated company-filing tasks relying on those clocks |
| Exact internal model cutoff unknown | Artifact-lineage research and genuinely prospective frozen tests | Clean pre-bound historical claims without a separate qualified control |
| Paired effect/power settings not yet measurable | Source QA and clearly labeled training/development-only untuned runs | A registered promotion comparison selected after its results |

Separate critical ambiguity from finite source precision. A wrong timezone, unknown price basis or missing contract deliverable can change the task. A small rounding difference may instead be bounded and tested for materiality under a predeclared tolerance. Report the original values, units and discrepancy; do not invent universal tolerances or require a perfect global warehouse before checking a bounded skill. Numerical/source-backed SFT can be justified by its own repeatable failure and held-out improvement even while market-edge research remains inconclusive.

## Pre-desktop work queue — December11 user request

Desktop/custom-model setup is pending. Continue useful independent preparation; this is not a reason to stop all research or to start unmeasured training. [US equity/index history plan](../03_data/us_equity_history_plan.md) now qualifies requested SPY/S&P500/Nasdaq routes and gives finite collection/cleaning instructions. Long Nasdaq index samples are reachable; no complete free decades-long constituent-price/lifecycle warehouse is established.

| Priority | Work that can proceed now | Concrete completion evidence | Current state / dependency |
|---|---|---|---|
| 1 | Qualify historical index/member/ETF routes and repair source-specific worker instructions | Pinned files, observed range, source definitions, event checks, rejection fixtures and explicit gap decision | First bounded pass completed in history plan/probes; twelve-event audit and price/action acceptance remain. No bulk download required |
| 2 | Finish a small set of richer analyst episodes: chart plus admissible earnings/macro/breadth/volatility evidence, including failures and nonactivation | Frozen input versions/availability, independent outcome store, calculation keys, outcome-blind reference claims and review status | Three public chart packets exist; contextual evidence and independent acceptance remain. Do not retrofit known outcomes into explanations |
| 3 | Prepare stronger original evaluation cases and adjudication | Group/split registry, scoring rules, sufficient/insufficient pairs, leakage/identity/action traps, reviewer instructions and protected custody | Public diagnostic/engineering fixtures exist; independently adjudicated protected set does not. Do not publish final answer keys while calling the set sealed |
| 4 | Validate small CPU data/feature/numerical development components | Date-range validation, causal-prefix checks, action/membership boundaries, explicit missing-state handling and independent arithmetic references | Existing indicator/scorer checks help; historical input acceptance and A/B numerical development still required. Do not select thresholds using final-test returns |
| 5 | Make execution handoff unambiguous | Baseline request hashes, exact models/settings, response schema, failure accounting and reproducible commands | Seventeen requests prepared; actual parent inference and its interpretation await a runner. Do not treat preparation as a result |
| 6 | Refine curriculum against demonstrated gaps, then conditionally train | Failure taxonomy linked to accepted corrective examples and fresh held-out comparison | Curriculum can be improved now; actual failure-driven data quantities/recipe cannot be finalized without baseline evidence |

These priorities preserve both standalone analyst skill and additive broader expertise. Index context is useful even without every constituent; a full price panel is not needed to test calculations/source entailment. Conversely, a price-only or static synthetic diagnostic cannot establish forecasting or profitable options execution. Hardware setup is not a prerequisite for the first four preparation tracks, while actual inference/training and prospective system comparisons remain unexecuted.


The user separately requested a small free-research untouched-model diagnostic. [09_untuned_analyst_benchmark](../09_untuned_analyst_benchmark/README.md) prepares15 historical asset prompts with model/evaluator boundaries and outcome accounting. It is an exploratory capability condition under the untuned-first order, not a replacement for the matched A/B/C forecast experiment, an accepted corpus or a new protected test. No hardware/model execution is implied by preparing it.
