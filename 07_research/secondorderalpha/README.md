# SecondOrderAlpha study

Started December 11, 2026 at the user's request. This folder studies the publication as a worked example of the analytical capabilities our specialist should acquire. It supplements [the active roadmap](../../01_strategy/roadmap.md); it does not replace its experiment order.

Confirmed scope: this capability must support **both standalone specialist training and addition to the broader financial specialist**. Standalone means adapting an existing open-weight model using this module and necessary general-market foundations; it does not mean training a base model from scratch or using only one author's posts. The desired capability closely follows this style of analysis and aims to improve on it where independent evaluations support that conclusion. Neither route is selected as the sole final architecture.

Read:

1. [Article review and analytical method](analysis_and_strategy.md): what was inspected, documented methods, inferred workflow, strengths and weaknesses.
2. [Article inventory](article_index.csv): sixteen inspected posts, with access status. This is not a complete archive.
3. [Inputs to track](source_tracking.csv): author-attributed sources versus our proposed replacements, field requirements and gaps.
4. [Training and evaluation plan](training_and_evaluation.md): capabilities, examples, controls and backtest design.
5. [Small-worker handoff](worker_brief.md) and [evidence record](evidence.json): bounded next jobs, access failures and unresolved questions.
6. [Independent data package](data/README.md) and [module manifest](data/module_manifest.json): reusable dataset boundaries, dependencies and standalone/additive comparisons. These specify future preparation; no training corpus exists yet.

Recommendation: reproduce and test the analytical process before teaching the model to imitate it. Useful analysis requires verifiable observations, explicit conditions, uncertainty and consistent follow-up. Newsletter fluency and retrospectively convincing charts do not establish forecasting skill.

Public article text was read without signing in, subscribing or paying. No article corpus, chart dataset, model output or market backtest was produced. No training-use permission was established. The browser exposed newer articles missing from search; direct HTTP archive/feed/about requests returned403. That is an access-route limitation, not evidence that those posts do not exist.

Current blockers: complete archive inventory; historical article-version bounds; exact custom-indicator formulas and parameters; qualified price/action and options histories; source clocks and historical consensus; independent claim audit; accepted evaluation population and development-derived statistical settings. These blockers are local to the claims they affect. Mechanics, extraction and conditional-reasoning diagnostics can start without a complete archive.
