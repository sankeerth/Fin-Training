# Evaluation blueprint version 1

## Evaluation structure

Maintain three distinct collections: public benchmarks for external comparison, an original project benchmark for relevant skills, and sequential historical/prospective episodes for economic claims. Public benchmarks cannot establish an uncontaminated trading edge. See evaluation_protocol.md for split, fill and statistical rules.

The accompanying evaluation_case_index.csv specifies 34 original case families, not completed labeled examples. Begin with a small applied diagnostic of checkable claims; expand by measured failures and uncertainty. Judgment-only labels require qualified adjudication. Do not generate thousands of answers before the rubric is validated.

## Scoring

Score answer correctness, grounding, temporal validity, tool execution and decision feasibility separately. Use deterministic scoring for formulas, schema and dates. For judgment tasks use 0–4 per dimension: 0 incorrect/unsupported, 1 major omissions, 2 partly correct, 3 correct with minor omissions, 4 correct and complete for the task. Critical errors override an attractive average: invented evidence, future information, invalid legs, incorrect loss exposure, or a materially wrong number fail that case.

Expert review should be blinded to model identity. Double-review an initial stratified subset, adjudicate disagreements, and refine the rubric before scaling. LLM judges can triage or supply a second opinion; their agreement is not ground truth. Save raw answers, normalized scores, tool traces, evidence and reviewer versions.

## Public benchmarks to qualify

- FinQA and TAT-QA: financial numerical and table/text reasoning. Keep separate from task-specific originals; prevent duplicate source-context contamination.
- FinanceBench: source-grounded financial QA. The published repository describes a 150-case open sample; do not assume the entire benchmark is openly distributed. [Author repository](https://github.com/patronus-ai/financebench).
- FinBen/PIXIU: broader task inventory and adapters. Select relevant English tasks and audit each component's license and overlap rather than importing the aggregate indiscriminately. [Author repository](https://github.com/The-FinAI/PIXIU).
- Salesforce FinEval: domain adaptation diagnostics; the card labels CC BY-NC 4.0. It includes broader financial material than our trading scope. [Dataset card](https://huggingface.co/datasets/Salesforce/FinEval).
- InvestorBench and FinLake-Bench/Profit Mirage: investigate agent evaluation and leakage methodology; neither substitutes for a frozen prospective test. [InvestorBench](https://github.com/felis33/INVESTOR-BENCH), [Profit Mirage paper](https://arxiv.org/abs/2510.07920).

These are secondary diagnostics, not a combined leaderboard score used as our trading objective.

## Forecast evaluation

Declare target, horizon, entry timestamp, universe and benchmark before model comparison. Assess probabilities with proper scores and calibration, numerical targets with suitable error/ranking measures, and action selections through full replay. Compare against unconditional probabilities, simple rules and tabular models. Report performance across time, sectors, liquidity and volatility regimes, with dependence-aware uncertainty. Keep abstention coverage visible so a model cannot improve apparent precision by answering almost nothing.

## Economic evaluation

Separate held positions from generated recommendations. Charge costs and account for simultaneous trades, capital use and unrealized losses. Match options contracts to historical chain observations; evaluate stale quotes and assignment scenarios. Strategy-only outcome tables are not a mark-to-market portfolio test. Hold fixed all non-model components when measuring the effect of training.

## Contamination and robustness probes

Include date/ticker masking, modified but internally consistent numerical facts, reordered/duplicated evidence, removal of a tempting future clue, revised economic values, contradictory commentary, missing tool results and stale data. Treat these as diagnostics rather than proof that pretraining memory has disappeared. Preserve original versus perturbed performance separately.

Test source-level generalization: hold out some authors/outlets and unseen event types, not only new rows. A model that repeats one newsletter's preferred narrative must not pass as general financial expertise. For options use unseen combinations of strike, expiry, price and volatility so memorized examples cannot dominate.

## Proposed gates

Before scaling SFT: audited labels and automated temporal checks work. Before promoting an adapter: no new critical mechanical errors, clear held-out improvement in intended tasks and stable general reasoning. Before asserting economic value: realistic replay and a registered comparison show robust incremental results. Before relying on prospective results: enough independent decisions/horizons and operational evidence, not a lucky short run.

Numerical thresholds remain to be selected after the first baseline and rubric pilot, before evaluating the final held-out set. Do not tune them after seeing the final result.

## Additional search and reasoning comparisons

Use FinSearchComp selectively to inspire time-stamped retrieval, historical lookup and source-reconciliation tasks. Its quick-start AkShare-compatible split is not the complete benchmark and is not automatically appropriate for US markets. Build original US fixtures with frozen evidence and compare exact answers/citations as well as tool costs. Fin-R1 and Fin-o1 inform numerical QA comparisons; audit their training-source overlap before interpreting public benchmark scores. None substitutes for economic replay or prospective evaluation.

## Implementation status

The [build plan and dependency map](evaluation_implementation_plan.md) now separates work that can begin immediately from data-dependent economic tests. A [28-case runnable development starter](starter/README.md) supplies original prompts, separate answer keys and a standard-library scorer. Local scorer/oracle checks passed; no candidate model was evaluated. The 34 case-family designs still need broader examples, expert adjudication and independently held-back promotion cases. Do not count engineering checks as model proficiency.

## Trading benchmark inspection update

[StockBench](https://arxiv.org/html/2510.02209v1) offers sequential trading and source-ablation ideas, but its historical 2025 window is not inherently uncontaminated for later checkpoints. Its selected high-weight DJIA universe is a bounded test scope, not proof of broad stock-market representativeness. Audit price/fundamental availability, costs and fills in code before reuse.

[Profit Mirage](https://arxiv.org/html/2510.07920v1) motivates memory and input-sensitivity probes. Comparing two periods with similar index returns does not control every regime difference, and synthetic perturbations do not independently establish causal understanding. Use such diagnostics alongside prospective tests. Neither a paper's contamination-free label nor its reported returns certifies our model or data.

## Expert adjudication and promotion decisions

Before drafting the proposed 165-case rubric pilot, adjudicate the eight expert packet designs with a few intentionally correct, incomplete and materially wrong answers. Establish which conclusions are determined by evidence and which admit several reasonable choices. Then expand cases using the clarified rubric; do not spend reviewer effort mass-labeling an unstable criterion.

Use separate dispositions for model failure, evidence/answer-key fault, and genuinely underspecified case. A bad reference answer is an evaluator defect to correct and version, not a reason to force the model to imitate it. For judgment cases record accepted alternatives and the assumptions that make them valid. A forecast can be well grounded yet lose money; a lucky forecast can contain incorrect reasoning. Score the reasoning at issue time and the probability/economics after resolution.

Proposed severity taxonomy: critical for future evidence, invented quotes/source claims, invalid contract/cash obligations or materially wrong loss exposure; material for a wrong input/calculation/interpretation that changes the analysis; minor for an omission or presentation defect that leaves the substantive answer intact. Apply severity using the actual task consequence, not a universal keyword list. Review the entire answer: correct JSON does not neutralize a contradictory explanation.

Each reviewed record should carry reviewer ID/version, blinded system label, task/evidence version, per-dimension scores, cited supporting/refuting spans, calculation trace, severity/reason codes, valid alternatives, confidence and adjudication result. Two independent initial reviews are especially useful on numerical conventions, scenario logic and borderline missing-evidence cases. Agreement is a quality diagnostic; correlated LLM judges do not replace an independent verifier.

For a paired model comparison, keep the same cases/evidence/tool budgets and report wins/losses/ties plus critical-error changes within each capability. Evaluate uncertainty at the event/template/time-block level appropriate to that slice. Resampling many correlated paraphrases does not create independent evidence. Report both improvements and regressions; an aggregate gain can hide a new options-mechanics failure.

Freeze primary score, critical-failure gate, minimum useful effect and uncertainty method before sealed evaluation. Use development/baseline pilots to choose feasible sample sizes; do not choose the final threshold after seeing sealed results. One small score increase or one favorable seed is a lead, not proof. Repeat training seeds only when the intended gain and observed variation justify the cost. Track every attempted configuration to make model-selection bias visible.

## Evaluator integration tests required for imported benchmarks

Before interpreting any imported score, verify a known-correct answer, known-wrong answer, missing response, malformed judge response, scalar/nested schema mismatch, duplicate ID, nonfinite/out-of-range score and stale reference. Check the final reported aggregate against independent per-case arithmetic, including all requested cases. Store evaluator failures separately; a sentinel such as -100000 is not a calibrated quality score. Do not drop empty answers and thereby change the model's task set.

The FinSearchComp static audit found concrete parser/aggregation/coverage issues in the inspected version; see [implementation findings](../07_research/repository_reviews/code_review_findings.md). We have not executed it. Borrow the task designs after qualification instead of importing headline accuracy blindly. Live data-fetch tasks require a fixed observation/reference timestamp, whereas historical lookup tasks require source/version identity. A fresh snapshot today cannot grade an answer issued yesterday without an explicit timing policy.

## Financial document judgment slice

Inspired by [the public investor-judgment case](https://thinkingmachines.ai/news/learning-to-replicate-expert-judgment-in-financial-tasks/), test whether a model selects evidence useful to a specific US stock/options question and horizon. Use original packets with relevant, irrelevant, duplicate, stale and superficially compelling distractors. Label relevance at decision time; do not label a story important merely because a large later price move is known.

Measure precision/recall and recall at a fixed reading/token budget, with a separate count of missed material disclosures and unsupported retained claims. Generic financial relevance differs from relevance to the stated thesis. Segment documents and retain exact supporting spans, dates and uncertainty. Investor preferences require an explicit rubric and valid alternative judgments; expert agreement alone does not establish forecast accuracy.

## Symbolic cases, missing premises and repeated trials

[FinChain](https://aclanthology.org/2026.acl-long.662/) supplies a useful template-and-step design reference, with evaluator caveats recorded in the code review. Allocate complete template families to splits; new numerical seeds alone do not establish generalization. Test new compositions and accepted alternative calculation paths. Keep public external diagnostic scores separate from original sealed cases. A generated executable answer can still encode an incorrect financial assumption.

[RealFin](https://aclanthology.org/2026.findings-acl.1255/) motivates a matched triplet: fully specified problem; same problem with an essential premise removed; same complete problem plus irrelevant detail. Reward a justified answer on complete cases and precise identification of missing information on incomplete cases. Do not teach blanket refusal. For options, vary deliverable, settlement convention, exercise style, timestamp and position sign individually. Missing information can permit a conditional answer or useful bound even when a unique number is unavailable.

Following [published agent-evaluation guidance](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), grade the environment outcome separately from what the model claims happened. Repeat selected high-impact cases under identical budgets with isolated state. Report first-attempt success, all-trials success and any-success as distinct diagnostics. An oracle selecting the best of many answers is not our deployed first-attempt performance. With correlated trials, do not infer all-trials reliability by raising a pooled mean to a power; measure it and retain task identity. Account for tool failures separately without deleting them from end-to-end results.

## Financial workflow benchmark ownership

S125 Herculean and S126 Rujun FinanceGym offer external diagnostics for complete workflows and cutoff-based reports. Pin paper, dataset and evaluator versions; the current Herculean abstract and card group tasks differently. Test environment state, allowed action constraints and evidence separately. A later-consequence rubric is not a proper probability score, and publication filtering does not establish an uncontaminated historical model. Keep forecasting/economics gates independent.

Disambiguate Rujun/FinanceGym (research reports) from FinanceGym/FinanceGym (financial multimodal UI actions). The latter is a lower-priority discovery lead for a future interface need, not a source needed for our first text/tool specialist.

[FinanceReasoning](https://arxiv.org/html/2506.05828v2) is a further external numerical candidate after qualification. Its repaired public tests overlap the source families behind other benchmarks; benchmark names do not establish independent cases. Reconcile original question IDs/documents and formula families before comparing scores or generating training tasks. Its function/document library is a reference candidate, not a wholesale pricing-tool whitelist. Record extraction, formula selection, arithmetic, unit/sign, timing and execution failures separately so training targets the actual error.

QFBench (S131) is an additional external quantitative-workflow candidate after oracle qualification. The scoped American-option audit shows why a test passing its own reference is insufficient: an algebraically constructed diagnostic may not measure the claimed numerical property. Add independent calculations and adversarial but financially valid outputs to imported-grader qualification. Keep these public benchmark tasks out of training.

FINESSE-Bench (S132) is a candidate for English technical-analysis/derivatives breadth alongside public numerical tasks. Use its per-domain scores after a small key/judge audit, filtering out non-US rules and unrelated scope. Freeze the specific release: paper and live repository describe different groupings. Treat confidence-interval-overlap tiers as an exploratory ranking heuristic, not a substitute for our paired difference analysis or evidence of equivalence. Public QA, exam reasoning and technical-analysis knowledge remain distinct from calibrated forecasts and executable returns.
# Correctness confidence and event probability

When requested, score a model's confidence that its specific answer is correct against independent adjudication of that answer. This is different from the probability of a future stock/volatility event and from a categorical missing-evidence flag. Name the target in the output/manifest; never reuse one ambiguous `confidence` number for all three.

For the optional E018 comparison, freeze answers and checks first, then compare self-evaluation/calibration methods. If training changes answers too, report answer accuracy as well. Use proper scores and error-versus-coverage curves; an always-abstaining or always-low-confidence system must not receive an expert-quality promotion simply because its calibration looks good. Include new formula/convention compositions and confidently repeated wrong answers, not only numerical variants. Abstention thresholds are selected on validation and frozen before promotion.

