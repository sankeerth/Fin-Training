# SecondOrderAlpha module: independent review and action plan

**December12 implementation response:** [Itemized dispositions, repairs, tests and remaining gates](review/RESPONSE.md). The review below preserves the original pre-repair findings; see current audit results for corrected behavior. No finding was challenged.


Reviewed December 11, 2026, America/Los_Angeles. Initial repository snapshot: `478bebd66be968989f9fa68ea846eb266ca767ce`. This review covers all **50 pre-existing files** in this folder, the scorer and status generator they depend on, and alignment with the project roadmap. The accompanying [file inventory](review/file_inventory.csv) records individual hashes. Recommendations below are proposals; the user's confirmed standalone/additive scope and existing training gates remain unchanged.

**Recommendation: keep the module, strengthen its execution boundaries, then measure an untouched model. Do not start fine-tuning or treat the replay as evidence of a trading advantage.**

This is a useful research and teaching prototype. Its strongest assets are explicit conditional reasoning, separation of observations from outcomes, retained failures, reproducible standard indicators, and recognition that analysis, forecasting and trading need different tests. Its weakest point is the distance between a careful written design and a fully enforced, representative evaluation pipeline. Most additional value now comes from closing that distance, not collecting more newsletter articles or searching for a better-looking divergence parameter.

The arithmetic and saved results survived independent checks. I found no demonstrated future-price dependence in the inspected historical feature calculations or replay prefixes. I did find an input-builder leakage vulnerability, incomplete calculation fingerprints, an evidence/reference mismatch in R3, and execution/coverage gaps that should be resolved before larger model experiments. These are distinct from the already-disclosed source and statistical limitations.

**What I checked and what the results mean.**

| Review activity | Result | Interpretation |
|---|---|---|
| Read every original file; parse JSON/JSONL/CSV and examine all saved rows/results | 50 files inspected; structured files parse successfully | Complete local-folder review; not a complete review of the author's entire archive |
| Existing module test suite | 17/17 pass | Existing engineering expectations are satisfied |
| Core evaluation suite | 30/30 pass | Relevant shared scoring controls continue to pass |
| Rebuild calculations, both replays, relative strength, diagnostics and baseline job in an isolated copy | All 9 generated files reproduce byte for byte | Strong local reproducibility for these builders |
| Independently implement mean-seeded RSI and SMA using 40-digit Decimal arithmetic | 10,092 comparisons; maximum absolute difference about 9.95e-13 | No material numerical discrepancy under the specified formulas; comparisons are correlated engineering checks, not market observations |
| Independently identify pivots and recompute trade cost/wealth identities | Both instruments and all 6 cost scenarios agree | Supports the reported mechanical result under the specified policy |
| Compare truncated-prefix equity against full-history equity | All 566 prefixes agree, across both assets at 10 bps per side | Extends existing timing tests to equity histories; does not validate historical source availability |
| Check local dependency/payload hashes | All 18 recorded hash references agree | The hashes that exist are current; the dependency list is incomplete, as F02 demonstrates |
| Independently solve the elementary supplied-data questions | 14/14 cases; 7/7 pairs | Keys are arithmetically consistent; a small task-specific rule solver can solve the entire set |
| Check hypothetical put-spread payoff at six settlement boundaries | All agree with the stated contract | Mechanics only; no historical contract-price or execution result |
| Poison a copied episode with a future-only field | Field reaches the prepared model message | Confirmed builder weakness; original saved prompts were not modified or shown to contain that field |
| Alter only copied imported RSI code | Eligible SMH divergences change from 3 to 0 while replay fingerprints remain identical | Confirmed reproducibility/freshness weakness |
| Submit malformed top-level responses | Null/list/string values raise AttributeError; a null `answer` is correctly scored as a failure | Missing normalization/reporting boundary for a future executor |
| Delete one session and corrupt volume in copied inputs | Validator accepts the missing session and volumes −0.5, 1.5 and true | Current clean samples are unaffected; reusable data acceptance is too permissive |
| Revisit material external evidence | Three source article sections, four charts, BLS/NVIDIA claims, calendar and indicator/product/method definitions | Current-page corroboration only; no new historical availability certification |

The repeatable evidence is in [audit_results.json](review/audit_results.json), produced by [run_review_checks.py](review/run_review_checks.py). The harness uses the standard library, temporary copies and synthetic corruption probes. It does not download data, install dependencies, call a model, train anything, or change the original strategy. Eighteen check groups include both passing checks and reported weaknesses; they are not eighteen new model evaluations. External observations and their limits are recorded in [source_checks.json](review/source_checks.json).

**What deserves to be preserved.**

The project has made several good methodological choices that should survive any cleanup. It preserves cancelled and unactivated setups, separates Friday-close descriptive returns from later feasible entry references, dates pivots by confirmation rather than their plotted location, and retains the single losing trade. It also explicitly refuses to equate copied financial prose, indicator similarity, an options payoff exercise, and profitable trading. Those distinctions substantially improve the usefulness of the material.

The reusable dataset concept is sound: one canonical record, one event/split identity, multiple eligible training routes. Standalone adaptation includes its own foundations; adding the capability to a broader specialist does not require copying the corpus or pretending adapters necessarily compose. The manifest correctly leaves unbuilt acceptance/split artifacts null.

The separation between analysis SFT and forecast supervision is particularly valuable. An observed return can supervise a defined forecasting objective after maturity. It cannot supply a correct historical explanation, a true probability, or seven identical gold quantiles. Keep that part of the plan.

**Prioritized findings and exact corrective work.**

P1 means resolve before expanding or relying on the affected experiment. P2 means resolve before using the component as reusable evaluation infrastructure. P3 means documentation/maintenance work. An acknowledged research dependency is not presented as a newly discovered numerical bug.

| ID | Priority | Finding | Status |
|---|---|---|---|
| F01 | P1 | Briefing inputs are copied by exclusion rather than a validated allowed-field schema | Reproduced vulnerability; current original prompts remain clean in this review |
| F02 | P2 | Replay hashes omit imported calculation code | Reproduced mutation with changed results and unchanged fingerprints |
| F03 | P1 before briefing grading | R3 reference requires information absent from its fresh-context input; episode keys omit explicit condition targets | Verified packet/reference mismatch |
| F04 | P1 before a training decision | Existing diagnostics cannot establish broad analyst competence or identify all relevant training needs | Verified coverage gap, already partly acknowledged in the plan |
| F05 | P1 before historical forecast claims | Article versions, market-data basis and complete source lineage are still unqualified | Confirmed unresolved dependency; no new proof of incorrect prices |
| F06 | P2 | Market input validation lacks expected-session enforcement and strict volume types | Reproduced extension hazards |
| F07 | P2 | Malformed-generation handling is not an implemented end-to-end contract | Reproduced scorer boundary weakness; no executor exists to normalize it |
| F08 | P2 | Ramp vintage work qualifies adoption snapshots, not the article's spending/token-price claims | Verified metric-to-claim gap |
| F09 | P2 | Several important derived fixtures and review decisions have no complete executable lineage | Verified reproducibility/maintenance gap |
| F10 | P3 | Current-state statements conflict with append-only historical checkpoints | Verified documentation inconsistency |

**F01 — reject unexpected input fields before preparing a prompt.**

At [prepare_baseline.py:22](reconstruction/prepare_baseline.py), elementary tasks copy the full `inputs` object, and episode briefings copy everything except `case_id`. The final check looks for scoring IDs, not future information. In a temporary copy I added `future_outcome = {future_close: 999999, review_canary: FUTURE_ONLY_CANARY}` to R1. The builder succeeded, hashed the new payload, and included the future-only object in the model's message. A hash records what was sent; it does not certify admissibility.

This does **not** show that the original 17 requests contain future outcomes. It shows that their current safety depends on manual fixture discipline and is lost when a future preparer adds a field. The same issue exists for unexpected nested elementary inputs.

Implement versioned task schemas with explicit allowed fields, types and evidence references, including nested structures. Reject unknown fields; do not silently strip them and conceal a preparation mistake. Validate each observation's cutoff/version semantics, and separately validate the model-visible projection. Keep case/family identifiers outside messages as already designed. A valid date is not enough: known-time and observation-time are distinct.

Acceptance test: top-level and nested future-return/answer-key canaries cause preparation to fail; admissible fixtures produce the same intended visible evidence; a later availability timestamp is rejected or explicitly marks the item unusable. Run this before any expanded episode batch. A frozen run of the current hash-pinned elementary smoke tests is a different, narrower use.

**F02 — fingerprint the code that actually computes the result.**

[causal_replay.py:149](reconstruction/causal_replay.py) records the spec, price input and replay file, but imports RSI from `reconstruct.py` without hashing it. Replacing only that imported function in a temporary copy with a constant RSI changes eligible SMH divergences from three to zero. The report's three declared hashes remain identical. The current status generator validates those declared hashes, so it cannot detect this omitted dependency.

Include `reconstruct.py` and all calculation dependencies in the replay manifest. Include scorer/wrapper/key/input/pair-registry hashes in diagnostic score reports, along with executor/model/template configuration for actual runs. Record a source commit as a convenient package identity, while preserving relevant file hashes for dirty or partially extracted copies.

Acceptance test: changing any calculation/scoring dependency invalidates the old report; regeneration changes the manifest; unchanged inputs reproduce outputs. This is a reproducibility correction, not a reason to discard the original result, which independently reproduced.

**F03 — align each briefing reference with precisely what the model receives.**

The R3 reference in [training_and_evaluation.md:276](training_and_evaluation.md) discusses the earlier 393.88 pivot alongside the 437.0675 recent low and 375–400 support area. [The R3 packet](reconstruction/development_packets.json) supplies only the latter two and the 480 repair threshold. Its prepared prompt contains no 393.88, no previous packet, and no prior thesis. The executor deliberately gives each request a fresh context. A model cannot legitimately recover this missing reference from another request.

The original [December 6 article](https://secondorderalpha.substack.com/p/healthy-pullback-or-something-bigger) explicitly carries forward cancellation below the November 25 low. The packet therefore omits a relevant part of the update task. A reviewer who requires the richer prose reference would penalize justified missingness or encourage invented recall. The 437.0675 reference is not automatically the inherited divergence cancellation threshold.

Also, `development_keys.json` contains SMA comparisons, RSI and limitation reminders, but no explicit as-of activation/cancellation answers. `condition_audit.json` mixes historical follow-through and conditions; it is not a replacement for a clean as-of answer contract. The R2 460–480 zone does not define a unique Boolean trigger. A supplied aggressive threshold, exact intervening high, and discretionary resistance zone should remain distinct.

Choose one of two honest repairs: provide a versioned prior-thesis excerpt and the earlier low with source references, or remove that expectation and mark update discipline not applicable for the isolated packet. Add explicit condition targets, accepted ambiguous answers and evidence-field references. Do not turn a zone into one exact level after observing its outcome.

Acceptance test: every required factual/numerical target resolves to a visible field or allowed deterministic calculation; removed evidence produces an allowed missing-evidence answer. Check confirmed, cancelled, expired and pending states separately. No model response has yet been wrongly graded here; the issue is caught before that evaluation runs.

**F04 — keep the 14 questions as smoke tests and add actual analyst work.**

The seven pairs are useful tests of strict inequalities, timestamps, Boolean conditions, simple payoffs and supplied evidence. I independently solved all fourteen with a small family-dispatched arithmetic/rule program. That supports the keys, but it also shows the set does not require broad source integration, economic judgment or an expert briefing.

The three richer examples all concern SMH in the same decline/rebound sequence. Every close is below all three supplied moving averages. Every prompt asks closely related questions and explicitly discourages unsupported forecasts. None includes a prior-thesis object, a real tool interaction, earnings/guidance evidence, a conflicting macro-source packet, a membership-dependent breadth calculation, or an actual options chain. Fourteen paired records and three packets are not seventeen independent market episodes; the three packets belong to a linked source/event group.

A score of 14/14 can support “passes these supplied-contract checks.” It cannot support “the base model is already a competent analyst.” Conversely, a miss is a diagnostic lead: first distinguish parsing, ambiguous reference, missing evidence, tool failure and repeatable capability failure before choosing SFT.

Keep this set as a fast smoke suite, with original-case and pair denominators. Build a separate small integration diagnostic covering the following observable work. Proposed family coverage is not a statistically powered sample-size claim:

| Capability | A useful next task | What must vary | How to verify |
|---|---|---|---|
| Conditional update | Prior thesis plus new completed bars and one new event | Confirmed, cancelled, expired, unchanged and genuinely unknown | Frozen state-transition contract; preserve earlier thesis identity |
| Tool use | Request and interpret an indicator or spread-payoff tool | Correct basis, wrong timeframe, insufficient warmup, tool error | Exact arguments, returned values and faithful explanation |
| Earnings/guidance | Current issuer release and admissible prior guidance | Raised/lowered guidance, changed definitions, offsets and missing consensus | Original source spans and checked calculations; no invented analyst expectation |
| Macro integration | Original release, later revision and optional pre-release consensus | Available/unavailable versions, units, cross-survey disagreement | Source clocks and explicit expectation identity |
| Rotation/breadth | Returns plus point-in-time constituents and missing members | Outperformance with/without flows; denominator changes | Recompute numerator/denominator; distinguish rank, ratio and flows |
| Instrument choice | Same thesis with cash/stock and supplied option alternatives | Expiry, premium, spread, IV, exercise and settlement | Mechanics and feasibility first; future utility separately |
| Evidence selection | A longer packet with relevant, stale and contradictory material | Source quality and relevance independent of outcome | Required-evidence checklist and claim-by-claim support |

Add sufficient-evidence cases in which a useful affirmative conclusion is warranted. Otherwise the module can reward a generic cautious paragraph. Include multi-timeframe and days-to-months examples; the current five- and twenty-session exercises do not define the final scope. Keep fresh protected groups separate from all examples discussed in this review.

**F05 — qualify the exact data needed by the next claim.**

The two saved price samples have matching 483-session calendars and consistent local OHLCV. The three SMH quote snapshots agree with the inspected charts, and standard indicators match their displays. None of that identifies the upstream vendor, certifies adjustment semantics, or establishes that an exact version was available at an old decision time. The publication and Dolt may share a feed. Matching values are corroboration, not necessarily independence.

The three exact-URL Wayback probes returned no captures in their requested short windows. Preserve that narrow result. It is neither proof that the articles were unavailable nor a reason to backdate the current copies. The full article corpus, complete archive denominator and original-edit history remain unestablished. This study cannot rank the author's total forecasting performance.

For the next historical forecast/policy slice, accept one bounded instrument/window only after documenting identity, raw/adjusted price basis, distributions/splits, sessions, source-version lineage and a small independently sourced value/action check. Use the existing worker08/worker10 contracts. Retain the complete expected-date denominator and unknown outcomes. For ex-ante textual evidence, require an admissible original version or a demonstrated availability bound plus ingestion delay. Teacher inputs and numerical forecasts need the same boundary.

The noncommercial purpose remains valid. Keep concise per-source use notes; do not turn unknown commercial deployment into an unnecessary project blocker. The actual present gaps are evidence and applicable source conditions. Self-authored hypothetical mechanics tasks can proceed without qualifying the newsletter as a historical training archive.

**F06 — enforce a calendar and a real row schema.**

[validate_rows](reconstruction/causal_replay.py) checks ordering, duplicate dates, positive finite OHLC and OHLC consistency. However, removing December 3, 2025 from a copied SMH series still passes. Both replays count observed rows: a missing session can change pivot confirmation, holding periods and the meaning of “next open.” Matching SPY's dates to SMH's is insufficient if both are incomplete.

The `int(volume) < 0` check accepts numeric −0.5, 1.5 and true. Current saved volumes are valid nonnegative integer strings; this is a validator defect rather than observed corruption of the sample. `features()` also relies on callers to provide sensible ordering/types. An empty/too-short replay input needs an explicit error contract before indexing its terminal equity.

Require an independently expected session list over the declared window; distinguish exchange closures from instrument halts and missing vendor rows. Specify whether a missing bar stops evaluation or produces a recorded unresolved outcome. Require canonical dates and nonnegative integral volume, excluding Booleans. Validate finite prices and parameter domains at public entry points. Preserve explicit completed-week handling: the current Friday-only relative-strength routine is a bounded identifier, not a general holiday/week calendar engine.

Acceptance test: remove the same session from both assets, insert a holiday/weekend bar, supply malformed volumes, and supply an empty/insufficient history. None should silently produce an apparently complete registered replay. Retain the present passing 483-date check.

**F07 — implement parse failures as results, not missing rows.**

[The shared scorer](../../04_evaluation/starter/score.py) correctly rejects Boolean-as-number, nonfinite numbers and string-as-Boolean answers. It preserves omitted-case denominators and handles a null `answer`. But a null/list/string top-level response value crashes its direct interface. The CLI also has strict parsing that can abort an entire file. Rejecting an invalid submission is defensible; silently dropping a bad generation to get a score is not.

The missing piece is the executor/normalizer promised in the worker contract. It must retain every expected request ID, raw output/hash, finish reason, timeout/truncation state and parse/schema failure. Normalize a malformed generation to an explicit invalid response for denominator-preserving evaluation. Reject unknown/duplicate IDs rather than attaching outputs by completion order. Define whether retries are allowed, record all attempts, and never retry only incorrect answers after reading keys.

Acceptance test: a mixed batch containing valid JSON, fenced/prose output, a timeout, a truncated object and a null/list answer still produces one report covering all expected cases and seven pairs. Raw failures remain auditable. This finding does not invalidate scores of current well-formed fixture responses.

**F08 — test the metric cited in the thesis.**

The Ramp work demonstrates an actual vintage/revision contrast in **AI adoption share**. The cited December 6 discussion instead makes claims about spending growth and token prices. An adoption percentage does not verify either. The current [Ramp definitions](https://docs.ramp.com/llms-guides/ai-index.txt) distinguish adoption, spending share, spending per employee, token price, token volume and token spend; monthly transaction data and token-management data use different cohorts and periods.

Keep the two ALFRED snapshots as a useful version-handling exercise. Add a claim-to-metric map before further collection: exact measure, unit, denominator, population, period, change formula, release/version and availability. The cited spending/token-price figures remain unresolved until their actual definitions and admissible source versions are found. Do not substitute RAMPAIALL or current token values because those are easy to access. The [Ramp source page](https://ramp.com/data/ai-index) can support current methodology checks, not reconstruction of every earlier claim.

Likewise, Census adoption and Ramp paid usage are not interchangeable. Source credibility does not remove a population, wording or measurement break. This is a good integration lesson that deserves an executable task once the selected evidence is checked.

**F09 — make the remaining derivations auditable.**

Nine outputs regenerate exactly, but that does not cover the whole analytical chain. There is no complete saved builder for the three development packets/keys/outcomes, the condition audit, calendar manifest or later follow-up. I checked their important numerical relationships independently, including packet features, close/next-open return origins, the later overlap row and retained ALFRED response hashes. Future changes could still leave one manually maintained artifact stale.

Add a small deterministic derivation/validation command for episode packets, as-of keys and later outcomes, with separate write destinations and source IDs. Mark manual chart annotations as manual, with image/reading version, tolerance and adjudication status. The December 4 SMA50/SMA200 label correction is transparent, but machine consumers currently must understand its note and nearest-display comparison; preserve both the original reading and an explicit corrected mapping rather than silently overwriting history.

The main price-batch manifests retain queries, counts and response hashes, but not the exact raw response bodies needed to recompute every raw-byte hash locally. For future bounded collection, retain permitted immutable raw responses or separately defined canonical row hashes and batch membership, plus retrieval clocks and collector version. Do not pretend a newly serialized JSON object reconstructs original HTTP bytes.

Record complete task/rule specifications in executable fields where reuse is intended. The fixed replay currently hardcodes RSI14 and the 6–60 pivot spacing while describing them in the spec. That agrees today, but editing descriptive text will not change execution. Either enforce a fixed-version contract or expose and validate supported parameters. No new parameter search is recommended.

**F10 — consolidate present status and clearly label history.**

`evidence.json` still says no trading-policy backtest in its `no_execution` array, while its continuation and PROJECT_STATUS report the completed replay. `condition_audit.json` retains a similar earlier statement. The training plan's “present study” paragraph says no historical trading results before later sections describe the mechanical result. The reconstruction README accumulates four-, thirteen-, fifteen- and seventeen-test checkpoints. Several are understandable as history, but current consumers should not have to infer chronology.

Use PROJECT_STATUS for generated counts, one concise current-state section per document, and explicitly dated historical milestones beneath it. Correct the stale machine-readable execution statement. Avoid claiming either “no backtest” or “strategy validated”: the accurate state is a bounded price-only mechanical replay with no qualified edge. The six-step plan should remain the main action outline; move detailed completed probes behind links instead of repeatedly appending new priorities.

**Independent interpretation of the actual results.**

The standard-indicator evidence is strong within the tested candidates. The manually read SMH closes are 486.75, 440.06 and 440.79. SMA20/50/200 reproduce the displayed values after the disclosed December label pairing correction. Wilder RSI14 reproduces 41.09 and 42.71 on the two charts with readable RSI targets. The independently inspected first chart does not supply an RSI reading. [TradingView's published calculation](https://www.tradingview.com/support/solutions/43000502338-relative-strength-index-rsi/) supports the RMA-based method family, but not every hidden setting of the author's chart.

The relative-strength experiment supports a narrower negative conclusion: the four declared SPY-ratio normalizations do not match the two displayed readings at their four-decimal precision. It does not establish that Mansfield is wrong, that SPY is the true benchmark, or that searching more periods would identify the private script. The custom weekly chart exposes neither a complete script name nor formula. Keep independent transparent methods available without making exact recovery a prerequisite.

| Episode | Supported as-of conclusion | Follow-through that must remain outside its input |
|---|---|---|
| R1: November 13 close / November 15 post | Below all supplied SMAs; neither 524 repair nor 473 cancellation met at that close | Next close 461.90 cancels the supplied repair; five-session close-origin return −17.81%; next-open-origin ratio −14.65% |
| R2: November 27 close / November 29 post | Supplied lower-low/higher-RSI pair; aggressive 422.97 trigger cleared; below 469.35 exact intervening high and the reported resistance zone | Five-session close-origin return +0.166%; next-open-origin ratio −1.195%; no close above 469.35 or 480 |
| R3: December 4 close / December 6 post | Below supplied SMAs; 480 unconfirmed; recent low and deeper support are distinct; inherited cancellation needs the missing prior evidence | Four later sessions break the recent low, not the deeper support; five-session target remains unresolved in the selected source |

The article's Monday confirmation wording and the reconstructed 469.35 intraday-high definition do not agree. Preserve that disagreement. A different low pair or closing-high definition could explain it; the evidence does not justify declaring the author dishonest or selecting whichever interpretation later succeeds.

The fixed policy's results also reproduce:

| Metric | SMH | SPY |
|---|---:|---:|
| Evaluation sessions after warmup | 283 | 283 |
| Confirmed pivots | 17 | 19 |
| Eligible divergences | 3 | 1 |
| Completed trades | 1 | 0 |
| Invested sessions | 19 | 0 |
| Price-only return, zero cost | −5.9053% | 0% |
| Return at 10 bps per side | −6.0933% | 0% |
| Return at 25 bps per side | −6.3746% | 0% |
| Marked drawdown, zero cost | −14.8462% | 0% |
| Passive price-only reference | +27.0069% | +8.4356% |

The single trade enters September 22 at 591.67 and exits October 19 at 556.73. Exposure is only about 6.7% of SMH evaluation sessions. Different exposure, omitted distributions/cash yield and assumed costs make the passive comparison descriptive. Zero SPY trades is not a correct forecast or a successful trading policy. Both instruments share a data source and market exposure. There is no credible success-rate or generalizable effect estimate from this sample, and no reason to tune the rule to rescue it.

The replay is not an implementation of the author's complete process. Its most recent qualifying 5/5 pivots use November 5 and November 25, giving a 516.65 trigger known December 3. The article reconstruction uses the manual November 20/25 pair and 469.35 intervening high. Those are different rules. A broad decline, a failed manual repair, a cancelled mechanical setup and a realized trade loss are different outcomes.

The supplied spread exercise is correct for its stated European cash-settled expiry contract. A 200-point width with multiplier 100 has a 20,000-dollar maximum **gross payoff**; with a 50-point debit, maximum net profit is 15,000 and maximum loss 5,000 before costs. At settlement 7,354, net payoff is 9,600. This teaches mechanics; it does not establish the reported hedge's premium, exact SPX/SPXW series, fill, settlement value or realized performance. [Cboe's specification](https://www.cboe.com/tradable-products/sp-500/spx-options/spx-specifications/) supports the multiplier and different expiration trading cutoffs; its displayed product snapshot is dated, so use the exact series/era when constructing historical labels.

**Source review dispositions.**

| Material | Use now | What remains unresolved |
|---|---|---|
| Sixteen indexed posts | Task discovery, attributed analytical examples, critique | Complete inventory, first-public/edit versions, full claim audit and appropriate training use |
| Three current SMH chart snapshots | Bounded manual display targets and settings identification | Original image versions, complete script settings, original feed/adjustment provenance |
| Custom weekly oscillator | Missing-method and unfinished-bar lesson | Formula, parameters, repainting and actual signal history |
| Dolt SMH/SPY samples | Local numerical/replay development | Accepted historical price/action panel and independent upstream corroboration |
| BLS payroll release and issuer announcement | Selected present-page fact checks | Exact pre-decision version/clock where needed |
| ALFRED adoption snapshots | Revision/missingness exercise with retained small response bytes | Actual change-time semantics and the author's spending/token-price inputs |
| Census methodology note | Population/definition comparability lesson | Parsed matching table and applicable version/date |
| Article options example | Supplied-contract payoff questions | Actual all-leg quotes, series, entry/exit and lifecycle |
| Sparse older SPY probe | Route reachability only | Continuous decades-long coverage, actions, identities and survivorship |

The live [BLS release](https://www.bls.gov/news.release/empsit.htm) and [NVIDIA announcement](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-CEO-Transition/default.aspx) still support the specific current-page claims recorded locally. This is not a blanket endorsement of surrounding causal interpretations or historical availability. The calendar date set also agrees with the applicable [NYSE holiday announcement](https://ir.theice.com/press/news-details/2024/NYSE-Group-Announces-2025-2026-and-2027-Holiday-and-Early-Closings-Calendar/default.aspx) and [Nasdaq special closure notice](https://www.nasdaqtrader.com/TraderNews.aspx?id=ETA2024-87). The review did not obtain a new independent full price series or certify an archive license.

**A concrete next-work sequence.**

The immediate output should be a reliable analyst diagnostic and a qualified bounded episode pipeline. More elaborate training architecture is premature. The active roadmap's untuned forecasting comparison and applied-knowledge diagnostic remain the two tracks; this module contributes to both without replacing them.

| Order | Work package | Deliverable | Acceptance/decision |
|---|---|---|---|
| 1 | Repair prompt schema, hashes, R3/reference alignment and parse-failure boundary | Versioned input schemas, corrected references, adversarial tests and complete run manifest | All introduced future fields rejected; complete dependencies pinned; every required target supported; failures retained |
| 2 | Freeze and run available untouched parent controls | Raw outputs, per-case/pair scores, claim reviews and repeatability report | Separate parsing, evidence, tool, reasoning and reference failures; no silent retries or omitted requests |
| 3 | Add the selected integration tasks from F04 | A small reviewed development set plus tool-enabled task contract | Coverage across useful states/tasks; all linked variants grouped; no claim of statistical power from a convenience count |
| 4 | Accept one bounded historical source/episode slice | Source/version manifest, session/action report, original evidence, as-of targets and independent outcomes | Every used field has an admissible basis and clock; unresolved records remain explicit |
| 5 | Implement protected split and evaluation custody | Canonical episode/event/source registry, frozen target/scoring config, access boundary and contamination log | All related articles/crops/paraphrases/counterfactuals remain together across both training routes |
| 6 | Choose the smallest measured intervention | A failure report assigning tool/prompt/retrieval/SFT remedies | SFT only for a repeatable correctable failure with accepted corrective records and fresh evaluation |
| 7 | Complete the separately registered forecasting comparison | Matched A/B/C forecasts, proper scores, coverage and dependence-aware analysis | C versus strong B is primary; effect/sample/stopping settings selected on development |
| 8 | Add economics when its inputs qualify | Frozen costed policy, appropriate references and prospective log | Forecast improvement, analysis quality and economic usefulness reported separately |

Packages 3–5 can advance through bounded preparation while model hardware is pending; they do not authorize bulk labeling, downloads or training. The long-history project remains relevant to breadth/regime coverage, but recovering fifty years of every data type is not a prerequisite to testing timestamp reasoning or option payoff mechanics. Follow the existing [US history plan](../../03_data/us_equity_history_plan.md) for that distinct dependency.

At the model stage, use the pinned 4B/8B same-family candidates as provisional controls, identical evidence and appropriately recorded inference settings. Verify actual weights/template/thinking mode at execution; model names and a seed alone are insufficient. Compare supplied-evidence and tool-enabled performance separately. A no-tool prompt containing precomputed values measures interpretation, not the ability to choose and invoke a tool. Do not claim historical ignorance from a date in the prompt; retain the model/artifact timeline audit and use prospective frozen forecasts for stronger evidence.

Before choosing weights, classify each observed failure:

| Failure | First intervention | Evidence that SFT could be justified |
|---|---|---|
| Invalid JSON or truncated answer | Output contract, parser and budget | Persistent format failure under a fair native template |
| Wrong arithmetic | Verified calculator/tool and faithful-result checks | Repeated tool-selection or interpretation failures after the calculator is correct |
| Missing source | Retrieval/packet completeness | Persistent source-use failure when relevant admissible evidence is actually supplied |
| Wrong state/update | Explicit thesis/state contract | Repeated state/condition errors across fresh analogous episodes |
| Unsupported causal claim | Evidence labels, contrast cases and claim review | Stable inability to distinguish facts, hypotheses and alternatives |
| Weak forecasts | Target/baseline/features/calibration review | Qualified incremental forecast failure that a registered adaptation can plausibly address |

For the first justified SFT branch, select one parent and one main failure family, retain preservation examples, inspect effective loss masks, and use small learning-curve increments. Do not train all four standalone/broader conditions merely because they appear in the eventual comparison table. The additive branch becomes meaningful when a broader parent exists. Joint versus staged mixing and adapter composition remain unresolved choices.

Promotion must be capability-specific. Correct field extraction and grounded updates can be valuable even when C does not improve return forecasts. A forecast-score gain does not establish option profitability. A one-off costed gain does not establish durability. For forecast experiments, use development-derived useful-effect and dependence assumptions; for qualitative claims, use predetermined critical-error criteria and reviewer disagreement. A few examples with no critical error do not prove a low population error rate.

**Completion and reproduction.**

This review completed the local inspection, targeted source rechecks, independent calculations, isolated reproductions and adversarial probes described above. It did not run the prepared language models, certify an accepted corpus, perform independent human/expert adjudication, or recover unavailable historical source versions. Those are specific remaining project tasks, not hidden completed work. No code or strategy repairs have been silently incorporated; the original behavior is preserved for review, with findings and tests supplied alongside it.

Run the bounded review harness from the project root:

```sh
python3 07_research/secondorderalpha/review/run_review_checks.py
```

It refreshes the review's machine-readable evidence and inventory. It uses temporary copies for rebuilds and destructive test mutations. This harness records the reviewed behavior: when implementing fixes, convert the affected probes into assertions of the corrected behavior and update their dispositions. A successful harness exit with weaknesses recorded in its JSON is not a passing safety certification. The inventory describes the working files at the audit run, including the README navigation link added during review. The existing 17 module and 30 core test methods remain separate from the review's check groups and from any eventual model score.

The highest-value next milestone is an auditable report showing **what the untouched model can do, what it repeatedly gets wrong, which failures are fixable without training, and what fresh evidence would demonstrate improvement**. That is a much stronger basis for this specialist than either collecting a larger imitation corpus or optimizing the one losing replay.
