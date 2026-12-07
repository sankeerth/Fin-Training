# Specialization program: research-to-training recipe

The [ordered runbook](roadmap.md) now governs execution: untuned forecasting and applied-knowledge diagnosis come first; the branches below are conditional references, not required stages.

## Objective and evidence standard

Develop a model that reliably analyzes and forecasts US stocks, ETFs, indexes and options, using contemporaneous evidence and explicit uncertainty. This is noncommercial research. We adopt publicly supported methods from frontier and open-model teams, then test their value on this task. We cannot reproduce undisclosed internal company recipes merely from model branding. The [paper evidence register](../07_research/post_training_evidence.csv) distinguishes inspected sections, abstracts and our proposed transfers.

The durable result is a reproducible improvement loop: define capability, establish an untouched baseline, classify failures, curate corrective data, train one change, evaluate unseen tasks and periods, and keep or reject the change. Source discovery serves this loop. Large archives and elaborate agent teams are not objectives by themselves.

## What public recipes contribute

| Reference | Published idea to consider | Project adaptation |
|---|---|---|
| [InstructGPT](https://arxiv.org/abs/2203.02155) | Demonstrations followed by preference feedback | Define good financial answers and audit the feedback, rather than fine-tuning raw commentary alone |
| [Llama 3](https://arxiv.org/html/2407.21783v3) | Repeated data collection, response selection, SFT and preference stages | Generate new training candidates from current-model failures; retain independent validation |
| [Constitutional AI](https://arxiv.org/abs/2212.08073) | Written principles guide critique and revision | A finance rubric guides evidence/timing corrections; correctness still needs independent checks |
| [DeepSeek-R1](https://arxiv.org/html/2501.12948v1), [Qwen3](https://arxiv.org/html/2505.09388v1) | Verified reasoning, distillation and distinct small-model recipes | Use a capable existing instruction checkpoint and qualified teacher transfer; do not blindly rerun foundation-scale stages |
| [Tulu 3](https://arxiv.org/html/2411.15124v3), [Olmo 3](https://arxiv.org/html/2512.13961v1) | Skill-oriented data, decontamination and controlled mixture tests | Build capability slices and compare incremental source families |
| [Llama-Nemotron](https://arxiv.org/html/2505.00949v1), [OpenThoughts](https://arxiv.org/abs/2506.04178) | Candidate generation, checking and curation experiments | Generate a few candidate demonstrations and keep verified ones; inspect teacher errors |
| [Outcome-based forecasting RL](https://arxiv.org/html/2505.17989v1), [AlphaBet](https://arxiv.org/abs/2610.22684) | Dated evidence and proper-score forecasting rewards | A separate probabilistic forecasting branch, with event grouping and reward normalization audits |

These references support hypotheses and methods. None establishes profitable US options performance for our model.

## Choose the intervention from the measured failure

| Observed failure on training-pool/validation tasks | First intervention to compare | Evidence needed before a more complex branch |
|---|---|---|
| Unsupported or stale factual claim | Repair evidence/version retrieval and source-backed extraction SFT | Fresh independently sourced grounding cases; no cutoff violations |
| Wrong formula, sign, unit or contract cash flow | Qualified calculator plus verified SFT | Checker equivalence/edge-case audit before E008 reward training |
| Correct isolated answers but failed multi-step task | Frozen trajectory/correction SFT | Verified state transitions and tool recovery before stateful RL |
| Confident agreement with user or misleading source | Corrected SFT versus reviewed preference pairs | Blinded preference reliability and counter-pressure controls |
| Weak comprehension across several genuine source families | Targeted SFT/retrieval first; conditional CPT plus instruction replay | Domain gain without instruction/numerical/grounding regressions |
| Student repeats errors despite good offline demonstrations | Localized correction versus optional on-policy teacher feedback | Teacher quality, feedback alignment and matched reviewer/teacher effort |
| Poor probability/return/volatility forecasts despite correct mechanics | Target/label audit; simple numerical and feature-extraction hybrid controls | Proper-score gain on full held-out opportunity sets before outcome RL |
| Long tool trajectories lose key facts or overflow | Smaller responses and bounded context, then qualified compaction | Actual per-turn context preservation and summary-fidelity checks |
| Historical P&L improves but other scores do not | Audit data, fills, exposures and selection; compare simple rules | Independent engine checks, full trial ledger and forward frozen evidence |

These are conditional paths through the program, not nine mandatory training stages. Data acquisition should follow the diagnosed bottleneck. A source family is valuable when it supplies a missing capability or improves a controlled result, rather than merely increasing corpus size.

## Stage A: task and evaluation contracts

Freeze the capability taxonomy and output contracts before large training-data generation. A result must identify decision time, instrument, forecast horizon, evidence availability, assumptions and uncertainty. Separate factual extraction, numerical forecasts and trade construction. Include multi-turn questions, user pressure, contradictory sources, corrected releases, missing chains and failed tools.

Maintain development, validation and independently held-back promotion cases. Numerical variants derived from one template are one family for split purposes. Historical event packets, source documents, syndicated copies and repeated dates of one question must stay within the same split. Prospectively resolving forecasts are the strongest defense against foundation-model historical memory.

Deliverables: case manifest, source/evidence hashes, answer keys, critical-error policy, scorer/rubric versions, baseline run manifest. Existing starter fixtures are development assets, not sealed promotion data.

## Stage B: establish the strongest fair baseline

Begin with the provisional Qwen3-8B control and its native template. Compare no tools with identical deterministic/retrieval tools as separate conditions. Also compare a numerical model and simple forecasting rules. Measure which tasks the LLM already performs adequately. A financial reasoning checkpoint is a diagnostic comparator pending its applicable research conditions and overlap audit.

Evaluate reasoning/inference budget as a separate axis: short normal answer, additional reasoning, independent numerical verification, and a small candidate-selection or ensemble condition. Fix total budgets and evidence. More tokens or agreement among correlated candidates do not certify accuracy. Preserve financial QA, calibration and tool reliability scores separately.

## Stage C: curated SFT and verified teacher transfer

Build a compact core mixture of mechanics, extraction, evidence comparison, tools, conditional scenarios and structured forecasts/proposals. Candidate learning-curve budgets could be 250, 1,000 and 4,000 accepted examples; these are proposed experiment sizes, not a claim that any size establishes expertise. Stratify by capability, source, horizon and difficulty. Retain general numerical/instruction/tool tasks as a regression anchor; choose its share through validation rather than an inherited percentage.

For each qualified evidence packet, generate candidate demonstrations without future outcomes. Verify arithmetic, dates, cited claims, contract validity and missingness. Review judgment and disagreements. Retain informative counterexamples. Do not assume an articulate teacher or a majority answer is correct. For historical forecasts a teacher may remember the outcome; its explanation cannot certify a contemporaneous decision. Use teacher forecasts as explicitly labeled distillation targets only, distinct from actual outcome supervision.

Train assistant outputs/tool calls under the intended template, with prompt and environment observations masked appropriately. Inspect token labels on representative conversations, including multi-step tools. Detect truncated final answers and missing evidence. Pin model, tokenizer, code, preprocessing and data versions. Measure held-out gains before increasing volume.

Deliverables: accepted/rejected data manifests, source/teacher/reviewer provenance, loss-mask audit, adapter/configuration, failure-by-capability report.

## Stage D: a targeted correction loop

Use fresh training prompts and the current checkpoint to expose repeatable failures. Categorize incorrect units, unsupported facts, timing mistakes, insufficient evidence, invalid option structures, uncalibrated probabilities and excessive agreement with a user's market view.

Try the least complex intervention that matches the failure: corrected SFT, evidence retrieval repair, deterministic calculation, reviewed rejection sampling or DPO pairs. For a pair use the identical prompt/evidence/tool results and a material quality difference. Allow ties and both-bad outcomes. Reverse answer order for judge checks and audit verbosity/format preferences. Do not automatically mark every longer answer or every no-trade answer better.

A pilot of 100–300 genuinely distinct reviewed pairs can debug the preference recipe; it is not a performance guarantee. Compare against spending similar effort on corrected SFT. Keep a frozen reference adapter and promotion rules. Revisit the data mixture if improvement in one task causes another to regress.

## Stage E: verified-reward reasoning and tools

Only introduce RL when a reliable task/reward environment and relevant failures justify it. Start with payoff calculations, units, evidence cutoffs, tool validity and other checkable tasks. Use training-only generated families and independent held-out families. Keep the evaluation answer store out of training workers and reward generation.

Audit the actual trainer objective: reduction over tokens/sequences, advantage scaling, clipping, reference/KL behavior, rollout grouping, truncation and tool-observation masks. The label GRPO does not uniquely specify these choices. Monitor reward variance, all-correct/all-wrong groups, length, entropy, parse failures and independent answer accuracy. Preserve question diversity; do not remove difficult questions from reporting merely because they supply no training signal.

Do not let format/style rewards compensate for wrong financial answers. Validate checker behavior against ambiguous units, NaN, duplicate answer fields, copied gold markers and unsupported abstentions. A fluent critique is not a verified calculation. Learned process rewards remain optional because labeling cost and judge error can outweigh gains.

## Stage F: probabilistic forecasting training

This is a separate experiment from deterministic finance QA and from portfolio execution. Define event/return/volatility targets and score forecasts with proper rules, not retrospective prose or only directional win rate. See the [forecast contract](../04_evaluation/forecast_evaluation_contract.md).

Compare (1) numerical forecast baseline, (2) LLM-extracted event features feeding that baseline, (3) direct LLM probability forecasts and (4) calibrated hybrid/ensemble. Use strictly training/validation-era data to fit calibrators and ensemble weights. Direct generative SFT on strings 0 and 1 is not a sufficient recipe for teaching calibrated probability reporting.

An outcome-reward branch may use a bounded proper score, subject to gradient/normalization checks and robust holdouts. A single resolved event does not tell us its true probability; repeated dates are correlated. Evaluate generalization across events, times, issuers and regimes. Do not convert outcome labels into input evidence. Improvements on prediction-market questions motivate this branch but must transfer empirically to financial targets.

## Stage G: strategy economics and forward testing

Use a validated portfolio/execution engine to assess the incremental value of the model's information and decisions. Match position constraints and costs across variants. For options, a correct underlying direction does not imply a profitable option: entry IV, spread, carry, timing, exercise and subsequent mark-to-market matter. Separate index and ETF contract conventions.

Freeze the chosen system before forward paper testing. Log all forecasts, recommendations, evidence versions and fills. Let longer-horizon targets mature; do not select only quick winners. Full trading-return RL remains a later research branch, with simulator-quality and selection-bias gates.

## Conditional domain adaptation branch

If source-grounded comprehension or domain concepts remain bottlenecks despite focused SFT and retrieval, test domain text plus instruction replay/comprehension transformations followed by the same SFT. Compare data/compute-matched alternatives where possible. Old news may teach historical context without being valid as contemporaneous replay evidence. Stop this branch if it degrades instruction following or adds no held-out value.

## Iteration ownership

The main assistant owns hypotheses, source/recipe selection, failure interpretation, rubric decisions and experiment review. Smaller workers handle bounded extraction, deduplication, formatting and candidate drafts under acceptance tests. Domain reviewers adjudicate uncertain financial judgments. Deterministic tools verify mechanics. No bulk generation, model download, training or remote execution has started in this research phase.

## Additional published comparisons

[Phi-4-reasoning](https://www.microsoft.com/en-us/research/publication/phi-4-reasoning-technical-report/) motivates selecting tasks that the student can learn from rather than only collecting difficult teacher traces. [Magistral](https://arxiv.org/html/2506.10910v1) reports a normalization ablation with limited observed effect in its setting; this qualifies any universal recommendation inferred from other papers. [Gemma 3](https://arxiv.org/html/2503.19786v1) adds teacher-distillation/reward-robustness references. [APIGen-MT](https://arxiv.org/abs/2504.03601) suggests first creating task blueprints and checkable tool states, then interaction trajectories. These inform experiments, not mandatory additions.

The [proposed 1000-example seed allocation](../03_data/initial_data_mix.csv) gives a concrete starting budget across seven buckets. It is a planning hypothesis, not acquired data or a required final mixture. The first baseline and reviewer pilot should change the allocation. Run small ablations before committing to bulk labeling.

## Retention and data-selection comparisons

Recent financial-specific evidence strengthens the regression gate. [Data-Centric Post-Training for Financial Reasoning](https://arxiv.org/html/2609.10113v1) reports cases where ordinary SFT lost financial accuracy and a frozen starting-checkpoint distillation term helped. Treat this as a conditional retention experiment, not a guarantee or a reason to copy its loss weights. Compare untouched, ordinary SFT and retention-aware SFT with the same accepted data, optimization budget where feasible, and independent financial/general scorecards. Inspect whether preserving base behavior also preserves base errors. Parameter merging is another later branch requiring compatible checkpoint/tokenizer identity and separate held-out evaluation.

[ODA-Fin](https://arxiv.org/html/2603.07223v1) supplies a data-quality/difficulty selection reference. Its verifier is partly learned, and its reward grants some credit to correctly formatted wrong answers. We will not inherit that reward unchecked. Compare difficult-but-verifiable training selection with a stratified control; retain reporting over all task difficulty bands. Never use final-test failures as a training acquisition pool.

Separate three filters: topic relevance, sufficient context and answer verifiability. Add an independent correctness check. A short answer is not necessarily objective; a long answer is not necessarily unverifiable. Sentiment labels and trade preferences may encode judgment rather than financial truth. Learned filters are triage tools calibrated on our reviewer pilot, with false-positive/negative audits across options, macro and numerical tasks.

The [FinDAP paper](https://arxiv.org/html/2501.04961v3) includes joint CPT/instruction training and general-data replay, not only sequential CPT then SFT. Its task-adaptation and task-generalization results differ, including by full training versus LoRA. If adaptation is justified, compare sequential and joint routes as separate conditional branches; do not transfer a reported ratio by example count into an assumed token/loss ratio. Its modified preference objective also includes supervised likelihood, so it should not be labeled vanilla DPO.

## Train financial workflows as well as answers

The proposed [environment contracts](../04_evaluation/environment_contracts.md) define release interpretation, options construction, position management and forecast reporting as stateful tasks. Begin with frozen evidence and checkable tool/end-state results; use verified trajectories for SFT before optional reward optimization. Compare trajectory training with single-question training under matched budgets. This targets execution and error recovery, rather than only learning to produce financial prose.

## What belongs in weights, retrieval and numerical tools

| Component | Primary responsibility | Update policy |
|---|---|---|
| Specialist language weights | Financial concepts, evidence use, tool selection, scenario reasoning, structured forecasts and error recovery | Versioned adaptation after a measured capability gap; retain regression controls |
| As-of evidence store | Releases, filings, announcements, corrections, author viewpoints, dated broker/contract metadata | Append/version new evidence; retrieval enforces availability and provenance |
| Numerical tools/models | Indicators, option valuation, exposure/accounting, statistical forecasts and calibration | Independently tested versions; estimation/calibration confined to allowed training windows |
| Replay/forward ledger | Executable decisions, position transitions, forecasts, outcomes and costs | Immutable run records; mature labels resolved under registered rules |

Fresh market facts must arrive through inputs; post-training does not make a static checkpoint know tomorrow's release. Conversely, retrieval alone does not establish reliable calculation or reasoning behavior. Train the model to select, reconcile and use the appropriate evidence/tool rather than memorize every historical article.

Fifty-plus years of history can support regime diversity, base rates and market context. It does not supply fifty comparable years of option chains, intraday news timestamps or modern execution mechanics. Preserve era/modality labels and distinguish historical education from replay-eligible evidence. Compare recent/relevant versus broad-era mixtures as data ablations, retaining difficult older regimes in evaluation. Do not overweight one crisis by generating many nearly identical questions about it.

After forward testing begins, collect failures and resolved forecasts into a quarantined training candidate pool. Wait for each target's maturity; unresolved long-horizon trades are not losses or missing labels. Keep evaluator decisions separate from model-authored explanations. Compare a versioned challenger on fresh validation before replacing a frozen system. A few wins or losses do not justify automatic online fine-tuning, and a live evidence refresh need not trigger weight training.

## On-policy distillation and expert financial judgment

A relevant public case is [Bridgewater AIA Labs with Thinking Machines](https://thinkingmachines.ai/news/learning-to-replicate-expert-judgment-in-financial-tasks/): investor-labeled document judgments, expert reconsideration of disputed labels, task batching comparisons, a clipped policy objective and teacher regularization. Its base was Qwen3-235B, so this is an experimental-design reference rather than our hardware recipe. Its evidence concerns information filtering/interpretation, not swing/options returns. Public reporting on a cleared subset does not establish a downloadable complete training corpus.

Proposed transfers: define relevance for a particular instrument/question/horizon; route disputed training labels to reviewers while retaining a random audit to catch confidently wrong agreements; compare interleaved task batches against a fully mixed control; and promote teacher checkpoints using predeclared validation criteria with independent regression checks. A new validation high does not guarantee universally stronger behavior, especially after repeated selection.

[On-policy distillation](https://thinkingmachines.ai/blog/on-policy-distillation/) and [GKD](https://arxiv.org/abs/2306.13649) add a distinct optional branch: generate trajectories from the student and obtain teacher token feedback on those trajectories. This differs from SFT on stored teacher answers, from outcome-based finance QA rewards and from using a frozen base only to preserve behavior. Exact divergence, teacher signal and reward reduction define the experiment. Compare against verified offline demonstrations at matched task/teacher budgets.

Implementation prerequisites are qualified teacher quality and access, compatible tokenization/probability alignment, exact masks for prompt/tool observations, and a measured student failure this approach can address. Text-only teacher answers are not equivalent to token-level log-probability feedback. Teachers can reinforce financial errors or historical memory, so retain independent mechanics/evidence checks. No teacher sees future outcomes while producing contemporaneous demonstrations. Probability reporting still needs proper-score evaluation; matching teacher token preferences does not establish calibration.

TRL's [current GKD documentation](https://huggingface.co/docs/trl/main/gkd_trainer) exposes student-sample fraction, sequence distillation and divergence options under an experimental interface. The public [Tinker cookbook](https://github.com/thinking-machines-lab/tinker-cookbook) supplies reference recipes but relies on a hosted service. Study these implementations and adapt a minimal qualified local path later; no service signup, purchase or training is authorized in this phase.

## Reward validity before optimizer complexity

[Spurious-reward findings](https://proceedings.mlr.press/v306/shao26d.html) and [a subsequent noise re-verification study](https://arxiv.org/html/2603.16140v2) warn against interpreting every RL gain as newly learned expertise. Their settings and claims differ; neither makes noisy finance labels acceptable. The later study separately audits wrong annotations and inadequate answer-equivalence checks. We should do both before training: can the key be wrong, and can a valid alternative be falsely rejected?

For an optional reward stage, first audit clean keys and checker decisions with original positive/negative controls. Compare the unchanged policy and verified SFT first. A bounded format-only diagnostic may help distinguish structural compliance from financial improvement; intentionally corrupting labels is not a required production experiment. Preserve topic-, template- and source-held-out tests, and compare a second model only after the first pipeline is credible. Increased reward, longer traces or improved JSON compliance do not establish reasoning, calibration or trading value.

## Localized correction versus privileged information

[Fin-SD](https://arxiv.org/html/2610.36082) adds a useful control to E016: localize a failed derivation, preserve the valid student prefix, then compare targeted feedback with generic feedback and an ordinary corrected demonstration. Its generic-hint result does not establish that expert feedback is unnecessary for our smaller model or genuinely missing knowledge. The study excludes arithmetic slips from its update pool and reports some formula overlap with evaluation. Use independent new formula compositions and include arithmetic/tool failures in our scorecard. Do not inherit that exclusion as our curriculum.

A gold answer used to repair a self-contained training calculation is legitimate supervision. Keep it evaluator/teacher-side and evaluate the student without that answer. This differs from giving a historical decision teacher the later stock/option outcome and presenting its explanation as contemporaneous reasoning. Resolved market outcomes can supply registered labels or rewards; they must never masquerade as information available in the decision input. Privileged-hint experiments need their own label and unprivileged test condition.

The new NVIDIA finance SFT/RL releases (S123/S124) warrant a small artifact audit before generating replacements from scratch. Their workflow and source reconstruction contracts must match ours. Benchmark-informed seed generation also means we need a source/task-overlap check rather than treating a familiar benchmark as an independent final exam.

## Specialist teacher routing: later, only if it helps

NVIDIA's [released Ultra guide](https://raw.githubusercontent.com/NVIDIA-NeMo/RL/ultra-v3/docs/guides/nemotron-3-ultra.md) documents specialist teachers feeding task-routed on-policy distillation. Borrow the idea conditionally: a teacher strong at filing extraction may differ from one strong at options mechanics or tool execution. Start with one qualified teacher. Extend E007/E016 only if per-capability teacher tests show a useful difference; compare routing with the best single teacher under matched accepted examples and teacher cost. Deterministic calculators remain checkers, and a teacher's confident forecast is not an outcome label. Disagreements require evidence/adjudication, not majority vote by default.

Do not copy the guide's cluster layout or its illustrative last-100-row validation split. Our source/event/template boundaries and label maturity govern finance splits. A published flagship pipeline provides methods to test; it does not make every stage necessary for an already post-trained specialist starting checkpoint.

## Verifiable explanation quality versus claimed internal reasoning

[Anthropic's hint experiments](https://www.anthropic.com/research/reasoning-models-dont-say-think) reinforce a practical distinction: assess whether a financial explanation is supported and calculations are correct, without treating the prose as a complete transcript of the model's internal causes. Train concise evidence references, intermediate quantities, assumptions and checked tool actions. Longer reasoning text is not inherently a better training target or grader signal.

Add paired sensitivity checks under E010/V25/V32: alter an irrelevant authority hint; change one material input; remove a necessary source; and update an authoritative fact. Correct mechanics should resist the first and respond appropriately to the others. A behavior change can diagnose a failure, but does not expose every internal mechanism. Keep explanation correctness, answer correctness and outcome performance separate.

[RL capacity-boundary research](https://arxiv.org/abs/2504.13837) further motivates comparing first-attempt performance and inference budgets separately. Its finite math/code/vision experiments do not prove that all future RL cannot acquire knowledge. Our choice remains empirical: verified teacher transfer for a knowledge/solution gap, reliable rewards for a checkable behavioral gap, and independent evaluation of both. An oracle's best-of-many success is not a deployed forecasting result.

## Trading-specific post-training: adopt controls before claims

[AURA v4](https://arxiv.org/html/2609.36914v4) is a relevant stock-forecasting study: filtered SFT, selective compaction and context-aligned turn-level PPO. Its teacher is outcome-aware and its task selection uses realized moves; this differs from our default outcome-blind contemporaneous-demonstration contract. Its latest full-candidate comparison changes the 8B-versus-momentum ranking, and its score does not measure calibrated probabilities or net portfolio returns. Keep v1 and v4 separate; the latter adds news, different scales/windows and context training. Borrow context integrity and full-opportunity controls rather than importing hindsight rationales or its headline score.

Project proposal under E015/E016: first log exact per-turn context/observation hashes. If compaction is later needed, retain the actual pre-action context and summary provenance; recomputing old-policy log probabilities on a different later summary changes the update. Mask external summary tokens appropriately. Compare frozen bounded context, fixed compaction and learned selective compaction only after simple trajectories fail from context pressure. Adjudicate summaries for lost numbers, units, negation, timestamps and contract terms. No compaction trainer is selected now.

[Trade-R1](https://arxiv.org/html/2601.03948v1) offers an asymmetric semantic/return reward comparison. Its learned consistency checks are proxy judgments, not proofs of causality or true probability. Its short US evaluation follows CN training; its dynamic-semantic-reward abbreviation DSR must not be confused with Deflated Sharpe Ratio. Do not treat every lawful momentum rule as reward hacking simply because a model uses it. A grounded simple rule must remain a baseline.

Original reward sanity check: multiplying a negative return by a positive grounding score can reward lowering grounding, because -0.01*0 is greater than -0.01*1. This motivates sign-incentive checks, not automatic adoption of any particular replacement. Keep independent factual/mechanical gates, proper-score incentives and economic objectives separately reported. Rewarding persuasive consistency can still reinforce a wrong but coherent story.

The selected AlphaQuanter implementation adds classification, format, length and tool-use incentives; see [scoped findings](../07_research/repository_reviews/code_review_findings.md). Do not inherit a required tool-call count, a preferred reasoning length or a return threshold as financial truth. Compare source/tool removal and answer-only controls under E009/E015, and qualify the engine before any trading-return stage.

## Refreshed public recipe: preserve model-native training boundaries

The [Gemma 4 report](https://arxiv.org/html/2607.02770v1) adds a concrete serialization lesson: pretrained and instruction-tuned variants use different generation end tokens. It also discusses data filtering and attribution/hedging examples for factuality. Apply the general principle through the tokenizer/template audit rather than copying control tokens across families. The released report is a high-level recipe, not a complete reproduction package. The [model shortlist](../02_models/model_selection.md) now includes an optional Gemma 4 control and a concrete larger Qwen candidate, without changing the staged finance experiment plan.

## Confidence targets: a separate conditional comparison

Keep three questions distinct: is this particular financial answer correct, is sufficient evidence available, and will a defined future market event occur? They require different labels. A high-confidence explanation, a well-supported answer and a high event probability are not interchangeable. Option-pricing probabilities add another convention that must be named explicitly.

[Lin/Hilton/Evans](https://arxiv.org/pdf/2205.14334) trained verbal confidence using empirical subtask accuracy, then tested shifted arithmetic tasks. The coarse labels are not each example's true probability. [Anthropic's P(True)/P(IK) work](https://arxiv.org/pdf/2207.05221) distinguishes assessing a proposed answer from predicting ability to answer. Its limited RLHF temperature diagnostic does not prescribe our generation temperature or guarantee calibration after finance adaptation. [Later confidence-training research](https://arxiv.org/html/2609.33886v1) distinguishes locally learned accuracy from broader answer consistency. Consistently selecting the same wrong answer can still look confident.

E018 is optional, after a reliable answer/checker pilot: compare prompted confidence, a simple validation-fit calibrator and graded-answer adaptation at matched effort. First freeze the answer/verifier condition to isolate confidence quality. If adapters also change answer generation, evaluate task accuracy and confidence jointly against the unchanged policy; a model that becomes worse but accurately reports low confidence has not become a better expert. Use new capabilities/conventions, confidently wrong examples and missing-premise controls. Do not automatically request numeric confidence on every production answer.

Correctness labels come from independent verified answers under a named rubric, not teacher confidence. Future-event labels come from registered outcomes; evidence sufficiency is a premise/grounding judgment. Evaluate proper scores, critical-error risk versus coverage and ordinary accuracy separately. Fit calibration only on allowed validation-era data and refresh qualification after checkpoint/tool/prompt changes. This branch does not replace Stage F's financial forecasting comparison or its mature labels.
