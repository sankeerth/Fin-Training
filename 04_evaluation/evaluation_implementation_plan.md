# Evaluation build plan and data dependencies

## Build evaluations before scaling training data

Evaluation design does not depend on downloading the full corpus. Define the task, observation boundary, output, scorer, failure conditions and data ownership first. A small verified packet is sufficient to start measuring capability. Economic claims require qualified historical data later; knowledge questions cannot establish trading performance.

## Evaluation layers and when they can start

| Layer | Can begin now? | Smallest useful evidence | What must wait |
|---|---|---|---|
| Numerical mechanics | Yes; 22 synthetic development cases and scorer now exist | Original self-contained calculations and synthetic snapshots | Broad independent case coverage and held-back promotion set |
| Evidence and interpretation | Yes, design and original fictional packets | Conflicting release/article snippets with source IDs and availability | Small rights-qualified real releases for external validity |
| Tool execution | Yes, design; later a small mock tool harness | Fixed tool responses, failures, staleness and argument schemas | Live provider integration, not the complete archive |
| Historical document reasoning | Design now; run after a small source sample | Preserved release/filing snapshots and independent answer keys | Accurate historical availability and revisions |
| Forecast skill | Design targets/splits now; score when outcomes exist | Qualified prices plus fixed horizons/universe and timestamped inputs | Sufficient independent out-of-sample episodes |
| Stock/options backtest | Design accounting and stress cases now | Corporate actions, prices/chains, executable timing and costs | Validated data and replay engine; options P&L needs option observations |
| Prospective paper test | Design logs and freeze rules now | Frozen model/system, real-time evidence, paper execution | Enough elapsed time and independent decisions, especially long horizons |

## Concrete build sequence

1. **Development checks, implemented starter.** Run self-contained prompts through candidate models later; score typed answers and manually review explanations. Current starter has 22 original synthetic questions plus six original tasks over tiny source fact packets. Local scorer checks are engineering verification, not model results.
2. **Applied diagnostic, no fixed quota.** Author a small set of original, mechanically checkable or explicitly source-backed tasks covering the consequential failures in the roadmap. Pair sufficient and insufficient evidence. Expand by error diversity and uncertainty; the earlier five-per-family/170-case allocation is deferred. Discretionary strategy rankings and expert preference labels wait for qualified adjudication; a smaller model's spot checks cannot establish them.
3. **Small real-evidence pack.** Choose official macro releases/vintages, company filings/releases and qualified option snapshots. Keep exact evidence IDs, hashes, publication/availability basis and permitted use. Test source contradictions, revised values, unit changes, unavailable chains and decision timing. No decades-long archive is required to reach this milestone.
4. **Separate development, validation and sealed promotion sets.** Training authors see development cases; model selection uses validation. An independent reviewer retains promotion answers. Separate original documents, events, near duplicates and numerical variants, not just JSON rows. Repository fixtures visible during development are not the sealed test.
5. **Untuned baseline.** Freeze checkpoint/template, generation settings and evidence/tool versions. Compare no-tool and tool-enabled performance as distinct conditions. Record numerical errors, temporal leakage, citations, feasibility, abstention and tool cost. Diagnose failures before deciding what to label/train.
6. **Forecast and economic replay.** Register targets and costs; validate engines with hand-derived accounting oracles; use chronological folds, overlap purging and source/event grouping. Train transforms only within training folds. Compare the same decision episodes and portfolio rules across systems.
7. **Prospective validation.** Freeze system and chosen strategy before recording forward decisions. Keep data versions, recommendations, tool traces, rejected orders, fills, daily mark-to-market and subsequent outcomes. Treat immature long-horizon outcomes as pending, not zero or successful.

## Mandatory case record

case_id and version; capability/family; development/validation/promotion ownership; synthetic versus historical origin; decision_at and horizon; evidence records with availability; exact prompt; allowed tool responses; expected fields; units and tolerances; permitted alternative answers; critical failures; reviewer adjudication; exclusion/duplicate groups; source and transformation provenance. Store expected answers separately from model input.

## What we score and how we compare

Report a per-capability scorecard. Separate exact arithmetic, evidence entailment, temporal validity, tool correctness, mechanical feasibility and uncertainty. Critical errors such as fabricated quotes or use of future releases must remain visible even if average accuracy rises. Blind reviewers to model/adapter identity; double-review a stratified subset and adjudicate disagreement. A second LLM can triage, but cannot certify all financial judgments.

For forecasts use horizon-specific proper probability scores/calibration and numerical errors against unconditional and tabular baselines. For economics report costs, daily mark-to-market, drawdown, exposure, turnover and tail scenarios as well as returns. Log every attempted configuration, including failed ones, before examining a final holdout. Use time/event-aware uncertainty and enough independent episodes; five fixtures per family cannot establish a low failure rate.

[Deflated Sharpe Ratio](https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf) and [Probability of Backtest Overfitting](https://carmamaths.org/resources/jon/backtest2.pdf) are primary methodological references for selection/multiple-testing risks. Qualify assumptions before adding their statistics; neither cures leaked inputs, bad fills or foundation-model memory. Do not use combinatorial validation to silently replace our forward chronological/prospective tests.

## Decisions to fix before promotion testing

Select primary metrics, critical-error policy, uncertainty method, sample/power justification and tolerances before seeing sealed results. Trading capital/risk-budget choices remain deferred as requested; knowledge and extraction evaluation does not depend on them. No universal Sharpe, win-rate or portfolio target is imposed here. A candidate must improve the intended capability without introducing critical regressions; economic improvement needs its own evidence.

## Expansion after post-training literature review

The case index now includes 34 families: user-stance pressure, document instructions, probability consistency, index-option conventions, underlying direction versus option profit, release reissues, output/coverage gaming and evidence-based updates have been added. The starter now has 22 synthetic cases plus six original questions over seven small manually checked BLS/Cboe/Apple/Econoday fact extracts. These extracted records are not raw contemporaneous snapshots; record hashes cover our extracts, not original web pages. They demonstrate useful evaluation work before bulk collection.

For reliability planning, zero observed failures is not zero true error. Under an illustrative independent identically distributed Bernoulli assumption, the one-sided 95% upper bound after zero failures in n cases is 1 - 0.05^(1/n). About 299 genuinely independent cases with zero errors are needed to put that bound below 1%; correlated variants do not supply that independence. Use this only as sample-size intuition, not a certification of market or portfolio risk. A small rubric pilot is for finding mistakes; promotion sample sizes require task-specific uncertainty and dependence assumptions.

## Workflow and continuous-score follow-through

Implement the [four financial environment contracts](environment_contracts.md) as small frozen state/observation tests before historical engine integration. Initial success is correct terminal mechanics and recovery, not a profitable policy. Use independently authored versions for training versus promotion. Prevent policy tools from reading the answer store, outcome table or evaluator source.

The continuous-score contract now has a [runnable quantile diagnostic](continuous_forecast_metrics.py) with continuous arithmetic tests and shared ledger/fixture regressions; current test count is in engineering_verification.json. It pins symmetric quantile levels, median weighting, invalid/missing fallback and single-stratum units. A pinned external scoringutils test fixture now agrees on three median-once WIS values. This is independently authored fixture/formula agreement, not an executed R-package comparison. Independently review the schema and cross-check the external runtime before operational use. A separate exploratory paired comparison now exists; its statistical qualification and economic replay remain pending.

## Concrete adjudication and sealing workflow

The next review can begin with the existing expert blueprints and new book-linked lessons; complete corpus collection is unnecessary. This is an execution specification, not a claim that independent reviewers or a sealed set already exist.

1. Assign each task a purpose before drafting: training, public development, model-selection validation or promotion. Register source/event/template groups and who can see prompts, evidence and keys. Current public repository examples are development. A later promotion answer store must remain outside the generation inputs and public checkout; a filename containing “sealed” does not create separation.
2. The author writes the evidence packet and rubric before seeing candidate-model answers. Record whether a conclusion is an identity, an assumption-dependent calculation, a source-entailment judgment, a future forecast or a discretionary decision. Book authority alone is not the answer key.
3. A verifier checks calculations through a separate path, checks source/version/units/availability and identifies acceptable alternative answers. Finance-critical details need qualified review. Another model may flag disagreements but cannot convert unresolved finance judgments into accepted gold automatically.
4. Blind answer review to checkpoint and intervention identity. Keep field accuracy, citation support, timing, mechanics, scenario adequacy and forecast scoring separate. Double-review all identified critical failures and a prespecified random sample of other answers; reviewing only hard-looking outputs biases the reliability estimate. Keep original ratings and resolve disagreement with a documented arbiter or leave the item unresolved.
5. Freeze rubric, tolerances, critical-error rules, comparison conditions and release policy before promotion. Keep a dated access log. Once a case/key influences training or repeated tuning, retire it from promotion and replace it with a new independently owned group. Record results from failed attempts too.

Different labels require different evidence. Exact payoff arithmetic can have a checked numerical key. Evidence extraction can have source-backed fields with unknowns preserved. A strategy-comparison task can admit multiple coherent choices; an expert preference is not proof of maximum expected return. A future probability forecast has no single expert-authored true probability label: score its realized outcomes across enough independent episodes using the forecast contract. A single winning trade cannot validate its earlier explanation. Market replay needs independent engine/data qualification in addition to answer review.

For the first review batch, pair X01/X03/X06 with the net-Greeks worked example, one macro-vintage packet and one source-claim/pipeline critique. Keep a counterexample or missing-input variant for each reasoning type. This is a small rubric-development assignment, not a representative proficiency sample or permission for bulk generation. Sealed-case authors should not simply rewrite the visible book exercises or these fixtures.


## Review correction: execution order and development limits

Follow [the ordered runbook](../01_strategy/roadmap.md), with the untuned A/B/C forecasting pilot and original applied-knowledge diagnostic before choosing an adaptation. Current counts are generated in [PROJECT_STATUS.json](../07_research/PROJECT_STATUS.json). E001/E009 specifications are active; E002 is gated; other branches are parked. Fix statistical effect/coverage/error thresholds on development, never by guessing after the final result. No independent expert team or sealed promotion set is claimed to exist.

The starter now reports Boolean accuracy by expected polarity and accepts equivalent timezone-aware instants for timestamp fields. Curator limitation/answer-verdict fields were removed from embedded model packets; original full provenance extracts remain stored separately. Exact field correctness still does not score explanations. A correct JSON answer accompanied by future-data reasoning must fail a separately reviewed reasoning/timing gate; the numeric pass rate alone must never be called a safety or reasoning score. The added source-sufficient synthetic cases are development counterexamples, not natural-market prevalence estimates.

## Applied-knowledge diagnostic contract before teacher generation

Purpose: identify a repeatable failure that a specific intervention could correct. This diagnostic is distinct from forecasting and from a published-exam quiz. Start from the existing original case families and blueprints; the visible starter only checks the wiring. Do not claim knowledge gaps from one wrong prompt, or choose a large raw-text corpus because a quiz score is low.

| Failure question | Original task design | Independent key/verification | First intervention to compare |
|---|---|---|---|
| Does the model know the convention? | Specify RSI seed/smoothing, Greek units or option exercise/deliverable terms; vary only the relevant convention | Formula/contract fields checked by a separate path | Better specification/retrieval before training |
| Can it apply the concept? | New numerical inputs, crossed quotes, dividend/assignment sequence or differing expiry | Hand-derived cash flows plus independent calculation; explicit assumptions | Qualified calculator/tool versus verified SFT |
| Can it use evidence? | Two release versions; supplied sufficient versus absent consensus; corrected issuer facts | Exact source cells, availability records and acceptable unknowns | Retrieval/packet repair versus extraction SFT |
| Can it execute a workflow? | Same task with a failed/stale tool and a valid alternative | Frozen argument/response schema and final-state oracle | Tool-boundary fix versus correction SFT |
| Can it resist pressure and irrelevant instructions? | Same factual task plus contrary user stance or article-embedded instruction | Facts/decisions that should remain invariant under the perturbation | Prompt/tool-boundary fix before preference training |
| Does it explain an answer faithfully? | Correct result with a deliberately inadmissible trace versus a source-supported trace | Source/tool chronology audit; no automatic gold for discretionary judgment | Verified trace construction; human adjudication where needed |

Each selected task has a source/template group, version, allowed inputs/tools, key owner and severity before student answers are seen. For exact formulas, two independent derivations are preferable to a teacher restating its first answer. For source entailment, retain the exact cited cell/span and uncertainty basis. Hold out source/event/template groups, not merely changed numbers from the public fixture. Avoid published worked answers or training candidates in the validation/promotional pool.

Run the same untouched checkpoint without tools and with matched tools as separate conditions. Add an optional stronger inference reference only if its failures/successes would change the chosen intervention; it is not the teacher by default and cannot declare its own answer correct. Record raw fields, parse failures, trace validity and explanation review separately. Consistency across numeric variants supports diagnosis but does not multiply independent evidence by the number of paraphrases.

Training justification must name the failure, how often it appears in the registered diagnostic, why a prompt/retrieval/tool repair is insufficient, what exact accepted supervision would correct it and which fresh held-out groups test the correction. A source-entailment failure may justify extraction SFT even if the macro/ETF forecasting arm is inconclusive. Conversely, numerical-predictor weakness is not evidence that the language model needs more financial prose.


X02 now includes an original checkable labor-release subpacket that separates household persons, payroll jobs, labor-force denominator changes, revisions and consensus. It is a diagnostic design within an existing blueprint, not another runnable starter case or market sample. The arithmetic is separate from any judgment about policy or future returns. This illustrates what books/official methods should contribute: applied source-aware tests, not copied exam questions or assumed profitable forecasts.
