# Preliminary review of the financial specialist training plan

Latest review package: [December 6 project ZIP](../Fin-Training-research-review-2026-12-06.zip). Read [START_HERE](../07_research/START_HERE.md) for current counts, findings and remaining work.

## Goal and current stage

Develop an open-weight specialist for US stock, ETF, index and common options analysis, forecasting and swing/position trading over days to months or longer. Favor credible free sources and verified supervision, then test incremental value with rigorous evaluation, realistic replay and eventual paper trading.

This repository contains research, proposed training/evaluation contracts, source catalogs and small development scorers. It does not contain trained weights, an accepted full training corpus, candidate-model scores or a completed market backtest. Source and repository counts measure discovery, not independent approval.

## Read these first

1. [Goals and requirements](GOALS_AND_REQUIREMENTS.md).
2. [Research and training summary](RESEARCH_AND_TRAINING_SUMMARY.md).
3. [Detailed post-training program](../01_strategy/post_training_program.md).
4. [Evaluation blueprint](../04_evaluation/evaluation_blueprint.md), [forecast contract](../04_evaluation/forecast_evaluation_contract.md) and [development starter](../04_evaluation/starter/README.md).
5. [First corpus plan](../03_data/first_training_corpus_plan.md), [24-task worker pilot](../03_data/worker_specs/07_post_training_data.md) and [experiment register](../05_experiments/experiment_register.csv).

Use the [source index](../03_data/source_index.csv), [research evidence](../07_research/post_training_evidence.csv) and [scoped code findings](../07_research/repository_reviews/code_review_findings.md) to check individual claims. Reverify external artifacts before execution; inspection dates, artifact versions and review depth matter.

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
