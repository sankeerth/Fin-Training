# SecondOrderAlpha study

Started December 11, 2026 at the user's request. This folder studies the publication as a worked example of the analytical capabilities our specialist should acquire. It supplements [the active roadmap](../../01_strategy/roadmap.md); it does not replace its experiment order.

**Independent review completed December 11:** read [the comprehensive review and prioritized action plan](REVIEW.md) before expanding the prepared diagnostic or relying on its results. All 50 original files were inspected; 47 existing tests pass and nine generated files reproduce. Independent arithmetic agrees, while adversarial checks expose input-schema, dependency-hash, reference-alignment and execution-boundary gaps. [Review evidence](review/audit_results.json) is separate from model scores. The reviewed implementation is preserved; fixes remain proposed.

Confirmed scope: this capability must support **both standalone specialist training and addition to the broader financial specialist**. Standalone means adapting an existing open-weight model using this module and necessary general-market foundations; it does not mean training a base model from scratch or using only one author's posts. The desired capability closely follows this style of analysis and aims to improve on it where independent evaluations support that conclusion. Neither route is selected as the sole final architecture.

Read:

1. [Article review and analytical method](analysis_and_strategy.md): what was inspected, documented methods, inferred workflow, strengths and weaknesses.
2. [Article inventory](article_index.csv): sixteen inspected posts, with access status. This is not a complete archive.
3. [Inputs to track](source_tracking.csv): author-attributed sources versus our proposed replacements, field requirements and gaps.
4. [Training and evaluation plan](training_and_evaluation.md#six-step-delivery-plan-and-remaining-work): six-step status/remaining-work checklist, capabilities, examples, controls and backtest design.
5. [Small-worker handoff](worker_brief.md) and [evidence record](evidence.json): bounded next jobs, access failures and unresolved questions.
6. [Independent data package](data/README.md) and [module manifest](data/module_manifest.json): reusable dataset boundaries, dependencies and standalone/additive comparisons. These specify future preparation; no training corpus exists yet.
7. [Three-analysis reconstruction](reconstruction/README.md): actual SMH calculations, indicator-setting inference, condition audit, separate development packets/outcomes and limits.

Recommendation: reproduce and test the analytical process before teaching the model to imitate it. Useful analysis requires verifiable observations, explicit conditions, uncertainty and consistent follow-up. Newsletter fluency and retrospectively convincing charts do not establish forecasting skill.

Public article text was read without signing in, subscribing or paying. At the initial article-reading stage no article corpus, chart-image dataset, model output or strategy backtest was produced. A subsequent authorized bounded reconstruction saved483 single-instrument price rows and computed indicators. A subsequent fixed-rule causal development replay and14 paired diagnostics are documented below. No blanket article-training permission was established. The browser exposed newer articles missing from search; direct HTTP archive/feed/about requests returned403. That is an access-route limitation, not evidence that those posts do not exist.

Current blockers: complete archive inventory; historical article-version bounds; exact custom-indicator formulas and parameters; qualified price/action and options histories; source clocks and historical consensus; independent claim audit; accepted evaluation population and development-derived statistical settings. These blockers are local to the claims they affect. Mechanics, extraction and conditional-reasoning diagnostics can start without a complete archive.

**Settings inference advanced:** standard SMA20/50/200 and Wilder RSI14-close now have strong numerical display-match evidence across the selected dates. Exact private scripts and Mansfield parameters remain unresolved. The [priority table](worker_brief.md) distinguishes completed reconstruction work from pending model diagnosis, corpus acceptance, training and economic testing.

**Latest execution checkpoint:** [reconstruction results](reconstruction/README.md) include the all-opportunity causal replay, negative trade result,17 local engineering controls,14 paired diagnostic cases an unchanged-rule SPY transfer with0 trades, and a separate four-session later outcome check. [Training plan](training_and_evaluation.md) now gives an operational staged curriculum and a source-specific Ramp/FRED preparation contract. No trained-model, protected evaluation or trading edge has been demonstrated.


December12 review repairs are recorded in [the itemized response](review/RESPONSE.md). Strict input/execution boundaries and deterministic derivations are implemented; broader integration prototypes and shared split guards remain public development, with no trained-model or protected-evaluation result.
