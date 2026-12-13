# US equity and options model training

Build and evaluate an open-weight model for US stock, ETF and index swing and position trading, including their commonly used options strategies. Expertise, prediction quality, and profitable trading are separate hypotheses to measure.

## Start here

For preliminary feedback, use the [review guide and copyable reviewer prompt](00_project_handoff/REVIEW_GUIDE.md).

For a consolidated review, read [goals and requirements](00_project_handoff/GOALS_AND_REQUIREMENTS.md) and the [detailed research and training summary](00_project_handoff/RESEARCH_AND_TRAINING_SUMMARY.md). These include the full proposed sequence, data locations, current evidence, blockers and next steps.

For a fresh session or another model, read the [research handoff](07_research/START_HERE.md) first. The [expanded research charter](07_research/research_charter.md) defines the broad research mandate and review standards.


- [Project brief](01_strategy/project_brief.md) records the goal and working agreement.
- [Capability curriculum](01_strategy/capability_curriculum.md) maps 12 areas to teaching and scoring.
- [Runnable evaluation starter](04_evaluation/starter/README.md) and [build/dependency plan](04_evaluation/evaluation_implementation_plan.md) start without bulk data.
- [Capability/source readiness](03_data/capability_source_readiness.csv) tracks which inputs are still missing.
- [Evaluation blueprint](04_evaluation/evaluation_blueprint.md) and [worked fixtures](04_evaluation/worked_examples.md) make tasks concrete.
- [Research synthesis](07_research/research_synthesis.md) gives the current recommendation.
- [Repository inventory](07_research/repository_inventory.csv) records reuse choices and inspection depth.
- [Free historical archive plan](03_data/free_archive_access_plan.md) covers Yahoo and archive alternatives.
- [Books and curriculum](03_data/books_and_curriculum.md) and [66-title/edition index](03_data/book_index.csv) add author-hosted downloads, publisher excerpts and teaching priorities.
- [Author roster](03_data/individual_sources.csv) tracks bloggers and research writers.
- [Coverage and remaining queue](07_research/search_coverage_and_queue.md) makes the research resumable.
- [Detailed post-training program](01_strategy/post_training_program.md) turns public lab recipes into staged experiments and promotion gates.
- [First training corpus plan](03_data/first_training_corpus_plan.md) and [proposed seed mixture](03_data/initial_data_mix.csv) specify what later workers prepare.
- [Financial task environments](04_evaluation/environment_contracts.md) specify multi-step workflows and checkable terminal states.
- [Forecast evaluation contract](04_evaluation/forecast_evaluation_contract.md) separates probability quality from financial QA and trading returns.
- [Post-training evidence register](07_research/post_training_evidence.csv) records paper findings and limits.
- [Training strategy](01_strategy/training_strategy.md) explains the recommended sequence and alternatives.
- [Roadmap](01_strategy/roadmap.md) defines phases and evidence gates.
- [Model selection](02_models/model_selection.md) recommends the first checkpoint and later comparisons.
- [Source index](03_data/source_index.csv) catalogs candidates without downloading datasets.
- [News and social access findings](03_data/news_and_social_sources.md) separates Yahoo prices, article archives, X and YouTube.
- [Worker specification template](03_data/worker_spec_template.md) supports later collection and cleaning by a smaller model.
- [Research tracker](07_research/research_tracker.csv) records completed checks and remaining work.
- [Data and annotation design](03_data/data_design.md) defines the datasets we actually need.
- [Evaluation protocol](04_evaluation/evaluation_protocol.md) separates expertise, trading performance, and leakage controls.
- [Experiment register](05_experiments/experiment_register.csv) records comparisons before running them.
- [Paper trading plan](06_paper_trading/paper_trading_plan.md) reserves prospective validation for later.
- [Decision log](07_research/decision_log.md) preserves recommendations and deferred choices.

## Working agreement

Use the assistant as a research and strategy partner. Prefer concise decision memos, source metadata, reusable rubrics, and experiment designs. Do not download corpora, mass-label examples, generate large synthetic datasets, install training stacks, run training, or connect brokerage accounts unless requested. Broad research, actual repository code inspection, and small permitted feasibility samples are appropriate. Bulk preparation remains deferred.

Current state: see [generated project status](07_research/PROJECT_STATUS.json) and the [ordered runbook](01_strategy/roadmap.md). Catalog counts are discovery records; no model training, inference or market backtest has run.

While desktop setup is pending, follow the [pre-desktop work queue](01_strategy/roadmap.md#pre-desktop-work-queue--december11-user-request). The [US equity/index history plan](03_data/us_equity_history_plan.md) covers SPY/S&P500 and Nasdaq history, observed access, membership pitfalls and later collection instructions.

[Separate15-case untuned analyst starter](09_untuned_analyst_benchmark/README.md): independent historical research prompts, blinded model-input files, evaluator-only mapping/rubrics and a small forecast checker. No model run/training or accepted outcomes.
