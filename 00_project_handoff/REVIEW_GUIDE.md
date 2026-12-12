# Preliminary review of the financial specialist training plan

Latest review package: [December 11 project ZIP](../Fin-Training-research-review-2026-12-11.zip). Read [START_HERE](../07_research/START_HERE.md) for current counts, findings and remaining work.

## Goal and current stage

Develop an open-weight specialist for US stock, ETF, index and common options analysis, forecasting and swing/position trading over days to months or longer. Favor credible free sources and verified supervision, then test incremental value with rigorous evaluation, realistic replay and eventual paper trading.

This repository contains research, proposed training/evaluation contracts, source catalogs and small development scorers. It does not contain trained weights, an accepted full training corpus, candidate-model scores or a qualified economic backtest. A bounded price-only analyst-policy replay has run; it does not establish model skill or trading edge. Source and repository counts measure discovery, not independent approval.

## Read these first

1. [Goals and requirements](GOALS_AND_REQUIREMENTS.md).
2. [Research and training summary](RESEARCH_AND_TRAINING_SUMMARY.md).
3. [Detailed post-training program](../01_strategy/post_training_program.md).
4. [Evaluation blueprint](../04_evaluation/evaluation_blueprint.md), [forecast contract](../04_evaluation/forecast_evaluation_contract.md) and [development starter](../04_evaluation/starter/README.md).
5. [First corpus plan](../03_data/first_training_corpus_plan.md), [deferred preparation menu](../03_data/worker_specs/07_post_training_data.md) and [experiment register](../05_experiments/experiment_register.csv).

Use the [source index](../03_data/source_index.csv), [research evidence](../07_research/post_training_evidence.csv) and [scoped code findings](../07_research/repository_reviews/code_review_findings.md) to check individual claims. Reverify external artifacts before execution; inspection dates, artifact versions and review depth matter.

The latest model-timeline follow-through also distinguishes an unknown internal cutoff from a separately qualifiable public-artifact bound. Provider metadata and one archived Qwen announcement are evidence toward that route; no complete artifact/system audit or clean historical result has been accepted.

## Review prompt

You can send the following request with the repository or ZIP to another reviewer or model:

> Review this financial specialist post-training research plan critically against its stated user requirements. Treat recommendations as hypotheses and distinguish software checks from model results. Prioritize problems that would change the first training decision or invalidate evaluation. Cite repository file paths and specific passages for each finding.
>
> Assess whether the instruction-model baseline and verified-SFT-first sequence is justified; whether optional CPT, preference, distillation and reward branches have sufficient gates; and whether the proposed pilot is an efficient next step. Check the match between data, supervision, capability and evaluation, including long-horizon options.
>
> Audit temporal availability, outcome-conditioned demonstrations, historical model memory, survivorship, corporate actions, options quote/settlement/assignment conventions, forecast targets, proper scores, missing outputs, dependence and model-selection bias. Identify any source, model, paper or repository claim whose evidence does not support its strength. Do not assume a famous publisher, open client or dataset card proves quality or complete history.
>
> Return: (1) an overall assessment, (2) up to ten prioritized actionable findings with evidence, (3) essential missing experiments or controls, (4) what to simplify or defer, and (5) the smallest concrete next milestone and its acceptance criteria. Separate confirmed defects from questions requiring further evidence. Do not recommend bulk collection, training execution or subscriptions merely to increase scale.

## Decisions where feedback is most useful

- Is the first model comparison appropriately bounded and current enough to justify a frozen backbone?
- Do the 24 preparation tasks cover the most consequential failure modes, and what should change before expanding them?
- Who should independently adjudicate keys and protect promotion cases, and what must they verify?
- Which source bundles are adequate for initial supervised learning, and which remain unsuitable for historical replay?
- Do forecasting controls distinguish answer correctness, future-event probability, pricing probabilities and economic utility?
- Are any optional training branches premature, redundant or missing a meaningful comparison?

## Preliminary internal assessment

The strongest part is the separation of knowledge, dated evidence, deterministic calculations, forecast quality and economic results. The largest practical gap is execution evidence: no candidate baseline, independently adjudicated promotion set or accepted preparation pilot exists yet. The next milestone should qualify those interfaces on a small source subset before adding more training stages or large corpora. Broad source discovery should now be prioritized by which unresolved capability or evaluation dependency it closes.

This assessment comes from the same assistant that helped develop the plan; independent review remains valuable.

## Response to screenshot review, December 6, 2026

Evidence supplied: three photographs of `REVIEW_FOR_BUILDER.md`, round 1.1, reporting review of source commit `fe5602e`. Its attachment instructions were treated as review proposals; the user subsequently authorized incorporating the feedback. The reviewers' original detail files, response template and `repro_scorer_defects.py` were not supplied in this checkout. We independently reproduced the main denominator attack and built our own regression tests; we do not claim to have run their script or verified every external citation they mention.

| Item | Disposition | Change/evidence and remaining limitation |
|---|---|---|
| C1 opportunity denominator | Implemented engineering fix | `forecast_ledger.py` owns IDs/statuses separately; prediction outcome overrides rejected; omission retains denominator. Custody independence and complete market eligibility still require operational audit. |
| C2 free abstention | Implemented reporting/gate | Standalone valid-only versus explicitly named baseline-fallback system scores; default resolved coverage 100%; missing/invalid counts. Unresolved/censored labels remain visible; do not claim universal missingness correction. |
| C3 incorrect date-weighted names | Fixed | Actual row/session/event means now have distinct names and unequal-group regression test. |
| C4 uncertainty and target grouping | Partly implemented; inference qualification pending | One ledger-level target/units/horizon/bounds contract; matched paired moving-block comparison. Development-derived blocks/effect/sample size and sparse-calendar validation remain prerequisites, not invented defaults. |
| C5 fixture polarity/answer cues | Revised | Curator limitations/verdict fields removed from reduced model packets; four original sufficient-evidence counterexamples; polarity reporting. It remains a small visible development collection, not a representative competency benchmark. |
| C6 unscored bad explanation | Interpretation fixed; semantic review deferred | `reasoning_score=null`, explanation explicitly not_scored; regression demonstrates malicious explanation can pass numeric fields. Source/tool traces and independent review must gate any reasoning/safety claim. No false claim that numeric tests solve this. |
| C7 timestamp/family/JSON/bounds/test reproducibility | Fixed for current interface | Equivalent aware timestamps; corrected family IDs; duplicate JSON rejection in both forecast loaders; explicit target bounds and ledger stratum; 30 committed unittest methods and fixture hashes. |
| C8 memory | Estimates added; measurement deferred | `model_selection.md` shows state-byte assumptions, optional master-copy cost and unknown activation/context overhead. No fit guarantee or new hardware demand. |
| C9 model exposure timelines | Partly qualified | Three official cards/metadata pinned in access probe; no explicit cutoff line found. Later instruction/teacher exposure unknown; table and run-time requirements added. Retrospective results remain diagnostics. |
| C10 teacher/ceiling | Deferred deliberately | Separate roles documented; exact teacher and optional stronger reference not selected. Not required for the untuned pilot; must qualify before teacher-data generation. A stronger reference is not ground truth. |
| C11 nonexistent expert ownership | Corrected requirements | Do not assume reviewers exist. Restrict initial accepted keys to independently checked formulas/source entailment; defer judgment labels until qualified adjudication. |
| C12 stale counts | Generated status implemented | `07_research/update_status.py` derives one `PROJECT_STATUS.json` from catalogs/fixtures; current resume points there. Older dated research notes remain historical, not live status. |
| C13 catalog vocabulary/article versions | Implemented management schema/spec | Controlled statuses/dispositions; detailed earlier evidence retained. Worker 10 defines version-level hashes/times/usable counts. No acquired article-version table is claimed. |
| C14 model ordering conflict | Fixed | E005 now explicitly compares inference candidates before selecting first training backbone; roadmap and model-selection gate agree. |
| C15 numerical gates | Procedure specified; data-dependent values pending | Coverage default 100%; no unresolved critical accepted-data errors. Minimum worthwhile score effect, power and uncertainty settings must be derived/frozen on development before test. Not pilot-ready without them. |

D1–D8 are incorporated in the roadmap: untuned nested arms, sources separated by role, dated model versions, content-version availability, options structure versus physical forecasts, paired-score sample sizing, one active runbook and bounded model-size comparison. The runbook modifies one proposal: failure of this particular text pilot does not veto separately justified SFT for mechanics, tools or evidence use. Further broad cataloguing is paused in favor of targeted gap research; the user's full scope and free-first policy remain.

The review's “nothing has run” was not treated as a project defect. Engineering checks are appropriate at this planning stage. The two explicit gates are pilot readiness and training readiness. Neither has yet been passed. The first small source sample, development-derived comparison settings and eventual independent promotion ownership remain substantive work.


Subsequent self-audit corrected a bootstrap-unit mismatch: observed decision sessions and target trading-session horizons are not interchangeable for monthly releases. The paired tool now computes the actual label-window span across registered resolved origins and rejects shorter blocks in those same units. A synthetic sparse-monthly test covers the distinction. This improves engineering coherence without certifying power, stationarity or interval coverage. The current test count is in engineering_verification.json.
