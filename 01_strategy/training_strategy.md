# Recommended training strategy

## Recommendation

Follow the [ordered runbook](roadmap.md): first repair evaluation and run a bounded untuned forecasting pilot alongside an applied-finance diagnostic. Start from existing instruction-capable open weights; train verified SFT only after identifying a measured, correctable failure. Do not train a foundation model from scratch for the initial project. Continued pretraining remains a parked branch requiring a measured comprehension gap.

This is a proposed experiment order, not an established winning recipe for trading. QLoRA is a memory-efficient adaptation technique; it does not change the learning objective or prove that finance specialization helps.

## System design

Point-in-time market and event inputs feed deterministic feature tools and retrieval. The language model extracts events, synthesizes evidence, chooses tools, estimates conditional scenarios, and proposes structured actions including no trade. Separate forecasting models can estimate returns or volatility; the LLM must demonstrate value over them. A deterministic portfolio and execution engine later validates proposed actions and logs decisions. Current news and prices belong in inputs, not periodic weight updates.

## Stage 0 Baselines and evaluation

Freeze task definitions, an initial evaluation rubric, and a model revision. Measure the untouched model both without tools and with the same tools proposed for the trained model. Include simple technical strategies and a tabular forecasting baseline. Keep architecture, tool availability, and training changes separate in comparisons.

## Stage 1 Supervised fine tuning

Train on auditable demonstrations of event extraction, correct calculations through tools, evidence citations, conditional analysis, strategy mechanics, structured proposals, and abstention. Cover failures and ambiguous cases, not only successful trades. Teach short, checkable justifications; verbose hidden reasoning is not required.

Use multiple time horizons and an explicit decision timestamp. Expert demonstrations must be based only on evidence available then. A later profitable outcome must not be fabricated into a contemporaneously obvious rationale.

Start with a small, manually audited pilot before scaling. Data volume, epochs, context length, and adapter rank should follow learning curves and resource measurements rather than arbitrary targets.

## Stage 2 Continued pretraining branch if justified

Compare SFT alone against domain continued pretraining followed by the same SFT. Candidate text includes licensed educational material, filings, and financial research with clear provenance. Test whether the extra stage improves comprehension without degrading instruction following, general reasoning, or temporal integrity. Preserve a general-task regression suite. Unsupervised text requires no trade labels, but still needs filtering and rights review.

Using a base checkpoint for continued pretraining and then SFT is a distinct branch; it should not replace the initial instruction-model baseline without evidence. Do not mix raw financial prose and dialogue templates indiscriminately.

## Stage 3 Preference optimization if justified

Use DPO or a related preference method when the SFT model has repeatable behavioral failures such as unsupported claims, poor evidence selection, or unnecessary trades. Pair judgments on correctness, grounding, uncertainty, and action feasibility. Human-audit disagreement cases. Financial outcomes alone are insufficient preference labels because lucky decisions can win.

## Stage 4 Reward based experiments later

Use verifiable rewards first for constrained tasks such as payoff calculations or valid tool use. Trading RL is a later research branch because simulator artifacts, reward hacking, turnover, tail risk, and changing regimes can dominate the apparent result. Compare with simpler methods before allocating substantial compute.

## What should and should not be learned

Weights: durable concepts, tool use, evidence interpretation, structured analysis and decision discipline. Retrieval: changing facts, filings, news and calendars. Code: indicators, accounting arithmetic, payoff and Greek calculations. Forecasting models: testable numerical prediction tasks. Portfolio engine: enforceable constraints. Evaluate each component independently and together.

## Comparison discipline

Keep a frozen original checkpoint and separate adapters for each experiment. Change one major factor at a time. Track examples, provenance, revisions, compute, evaluation runs and failed trials. A larger model or more history is not automatically better.

Method reference: [Hugging Face PEFT quantization guide](https://huggingface.co/docs/peft/developer_guides/quantization), reviewed 2026-12-04. This supports quantized adapter training mechanics, not trading performance.

## Research-informed comparisons

See [research synthesis](../07_research/research_synthesis.md). Add FinDAP-inspired domain text with instruction replay and AdaptLLM-style comprehension transformations as controlled alternatives to SFT alone. Match data and compute budgets where possible and separate recipe improvement from simply using more tokens. Raw continued pretraining is not a required stage. Audit every imported dataset for held-out benchmark contexts and teacher outcome leakage. Existing finance-specialized checkpoints are diagnostic controls pending license/provenance review.

## Financial reasoning recipes versus trading rewards

[Fin-R1](https://github.com/SUFE-AIFLM-Lab/Fin-R1) and [Fino1](https://github.com/The-FinAI/Fino1) motivate an optional SFT-to-verifiable-reward experiment for financial QA. Their reported gains are not evidence of profitable US options decisions. Use independently checked answers, unit/convention tests and source-disjoint held-out documents. Do not reward long explanations or a minimum reasoning-step count. Prefer concise calculations, evidence and tool traces.

[Trading-R1](https://arxiv.org/abs/2509.11420) is a distinct trading-focused curriculum/reward reference. Its paper describes a narrow equity/time sample; the current linked repository presents an API-backed research terminal. Neither establishes a reproducible open training pipeline we have validated. Trading rewards remain a later, separately audited branch.

## Meaning of controlled comparisons

These are alternative experiments, not compulsory training stages. Compare each change against an unchanged reference on the same held-out tasks, evidence and tools. Keep independent adapters/checkpoints so a failed experiment does not contaminate the reference.

| Experiment | Plain-language meaning | Concrete comparison | Reason to keep it |
|---|---|---|---|
| Domain adaptation | Further teach the model financial language/concepts using qualified financial text, possibly mixed with instruction examples | Same starting model: SFT only versus domain adaptation then the identical SFT | Better comprehension on unseen documents without instruction-following or numerical regressions |
| Preference training | Teach which of two answers is better, using audited comparisons | SFT model versus same model plus reviewed preference pairs | Fewer unsupported claims, missed caveats or infeasible proposals; not merely a more confident style |
| Verifiable financial rewards | Reward answers that can be checked independently, such as payoff arithmetic or valid tool arguments | Same SFT starting point, with versus without a narrowly scoped reward-training stage | Better held-out accuracy without reward gaming or inflated explanations |

For example, a preference pair may favor an answer that says consensus is missing over one that invents an inflation surprise. A verifiable reward can check a spread's maximum loss; it cannot certify that a bullish thesis will make money. Trading-return rewards are a separate later problem.

Freeze the training/validation split, count all attempts and compare learning curves. Extra domain training also adds compute: report that cost and, where feasible, compare with spending the same extra budget on more SFT. Do not attribute gains to the objective if evidence/tools or total training data changed at the same time. Keep an experiment only if it improves the intended outcome enough to justify its cost and complexity.
