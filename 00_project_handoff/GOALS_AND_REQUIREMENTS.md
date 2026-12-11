# Goals and requirements for the financial specialist model

Updated December 11, 2026. Workspace: `/Users/sy/Documents/Fin Training`.

## The intended result

Develop an open-weight AI model that becomes a highly capable specialist in US stock market swing and position trading, including commonly used options strategies. It should understand financial evidence, reason accurately, make useful forecasts and support executable trading decisions. Ultimately, test its contribution with rigorous historical evaluation and a paper-money trading account.

The ambition includes prediction accuracy and practical trading usefulness. This is not merely a financial chatbot, sentiment classifier, exam-answering model or document summarizer. Those narrower tasks are supporting capabilities. Separate evaluations are necessary to establish whether knowledge and reasoning improvements actually improve forecasts and decisions.

## Confirmed market and instrument scope

- US-listed stocks, ETFs, US indexes and their commonly used options.
- Holding periods from days through months, with longer horizons allowed when relevant. The earlier suggestion of 2–20 trading days was not accepted as a restriction.
- Long calls and puts, covered calls, cash-secured puts, vertical spreads, protective puts, collars, straddles, strangles, butterflies, condors, calendars, diagonals and other relevant common structures.
- Robinhood's available strategies are a reference for coverage, not a permanent limit or a chosen brokerage integration. Actual support depends on dated platform, instrument and account rules.
- Global developments can be inputs when relevant to US markets. Standalone trading in crypto, futures, foreign stocks, currencies or bonds is outside the current objective. Rates and other markets can still provide context and model inputs.

## Capabilities the model must develop

1. Understand market sessions, order types, liquidity, security identity, corporate actions and delistings.
2. Understand indicator families, their formulas and conventions, their relationships, and their limitations. Coverage should be systematic and extensible rather than a finite list silently presented as all indicators.
3. Read earnings, guidance, filings, company announcements and financial news; distinguish reported facts, forecasts, opinions, rumors and corrections.
4. Interpret inflation, employment, growth and monetary-policy releases, including actual values, prior values, revisions, expectations and publication timing.
5. Reconcile multiple sources without counting repeated copies of one story as independent confirmation.
6. Produce explicit forecasts by instrument and horizon, with probabilities or distributions that can be scored after resolution.
7. Understand option payoffs, Greeks, implied versus realized volatility, skew, term structure, expiry, exercise, assignment, settlement and adjusted deliverables.
8. Compare feasible strategies against a stated thesis and objective; distinguish a correct stock direction from a profitable option trade.
9. Update a thesis and manage positions as evidence changes, while accounting for costs, cash flows and portfolio interactions.
10. Use retrieval, calculators and numerical forecasting tools correctly, with traceable inputs and results.
11. Identify missing, stale or contradictory evidence and state specific limitations without using blanket abstention to avoid evaluation.
12. Resist unsupported pressure to change a conclusion, while responding appropriately to genuine new evidence.

The detailed mapping is in [capability_curriculum.md](../01_strategy/capability_curriculum.md).

## Training and research requirements

Start with one model and a reproducible baseline. Compare other models and methods as evidence accumulates. The choice between pretrained-base adaptation, instruction-model specialization and optional continued pretraining must follow the measured task gaps; no final backbone or optimizer has been established by performance yet.

Study published post-training methods from leading companies and research teams, including but not limited to OpenAI, Meta and Anthropic. Consider supervised demonstrations, teacher transfer, preference feedback, verifiable reasoning rewards, tool/workflow training, retention and forecasting-specific objectives. Adapt methods to this project rather than copying every stage of a flagship pipeline or claiming knowledge of private internal recipes.

Conduct broad source and GitHub discovery, then inspect promising artifacts deeply enough to decide what to adopt, adapt or omit. Keep source-specific evidence and unresolved questions. An inventory entry is not approval, and a README review is not a whole-repository audit.

Prioritize credible free and openly usable material before paid data. Explicit priorities include Yahoo Finance and other major financial publishers, official releases, trusted bloggers and individuals such as The Kobeissi Letter, and credible institutional/expert X and YouTube sources. Inspect individual claims and provenance rather than treating popularity or credentials as proof of accuracy.

Consider 50-plus years of useful history where reachable and appropriate. Different modalities have different coverage: a long macro series does not establish equally long article, consensus, quote or option-chain history. Identify actual coverage and gaps without imposing a recent-only restriction.

This is noncommercial research with full accuracy ambitions. Research-eligible sources can be considered within their conditions. Preserve concise access/provenance notes; commercial deployment hypotheticals should not dominate the research.

## Evaluation requirements

Evaluation is a central workstream and begins before the entire corpus is downloaded or parsed. Assess financial knowledge, evidence interpretation, numerical correctness, tool use, forecasting, decisions and economic results separately.

Use independently checked cases, source/event/template separation, protected promotion tests, appropriate baselines and explicit critical-error reporting. Account for historical information availability, revisions, survivorship, corporate actions, overlapping targets and possible historical knowledge in the starting model. Properly define and score probability and distribution forecasts.

Backtests must use realistic execution, costs, liquidity, contract conventions and lifecycle accounting. Compare the model with simple trading rules and numerical predictors. Eventually freeze a system for prospective paper trading and retain forecasts and decisions before outcomes occur. No specific return, drawdown or win-rate threshold has been requested or agreed.

## Division of work

The main assistant acts as the research and strategy brain: choosing methods, qualifying sources, designing supervision and evaluations, writing bounded worker instructions and interpreting results. Smaller models or scripts can later perform approved acquisition, cleaning, formatting and candidate preparation.

Avoid bulk collection, large-scale labeling or synthetic generation, dependency installation, training execution and brokerage setup in the current phase. Small permitted feasibility samples, original evaluation fixtures and scorer checks are appropriate when they answer a strategic question. Do not spawn subagents without the user's request.

Maintain an organized, resumable workspace. Save requirements, decisions, findings, source names/locations, preparation instructions, blockers and next steps so another session or model can continue. During authorized sustained research, continue useful independent work across checkpoints, provide progress updates and save state; actual execution limits and user interruption can still stop work.

## Resources and deliberately deferred choices

The user has two RTX PRO 4000 GPUs in one desktop and one RTX PRO 6000 in another. The desktops have approximately 32–64 GB system RAM and 2-plus TB SSD capacity. Exact GPU editions and VRAM are not confirmed. The separate desktops do not supply one shared VRAM pool.

Hardware optimization, execution debugging, account size, drawdown budgets, final broker, exact training schedule and paid purchases are deferred. Do not repeatedly ask for them while designing the strategy and data program.

## How to judge alignment with the user's goal

The work is aligned when it advances a measured financial specialist toward useful US swing/options analysis, forecasting and decisions, while preserving an affordable path to implementation. It is misaligned if it becomes an endless list of datasets without adoption decisions, generic financial QA without the trading objective, historical profit claims without valid execution, or bulk processing that consumes the main assistant's effort without improving the strategy.

The current staged approach is: credible evidence and eval contracts, a fair existing-model baseline, verified specialist training, measured refinements, realistic replay, then frozen forward paper testing. The [detailed handoff](RESEARCH_AND_TRAINING_SUMMARY.md) records its current state and remaining work.


## Review-driven planning agreement

The user authorized implementing the critique, self-checking the corrections and continuing useful source research. The ordered roadmap now prioritizes a bounded untuned forecasting comparison and an original applied-finance diagnostic before failure-targeted SFT. This changes the order of experiments, not the ambition to train a highly capable contemporary financial specialist. Chronological model controls are optional evaluation tools, not a requirement to restrict the final model to old knowledge. Broad source coverage remains indexed; targeted qualification now takes priority over more undirected catalog entries.

No independent expert panel, accepted historical market ledger, measured training fit or final statistical threshold is assumed to exist. Discretionary labels and advanced training branches remain gated. Keep only the latest project ZIP and refresh it at coherent committed checkpoints.


## Confirmed independently trainable analyst capability — December11

The SecondOrderAlpha-inspired capability has two valid destinations: a standalone specialist adapted from a general open-weight checkpoint using this module and necessary general-market foundations, or an additional capability of the broader financial specialist. Preserve both paths. The objective includes closely comparable analysis and potentially better independently measured forecasting/decision value, without overfitting. Standalone does not mean base training from scratch or one-author-only learning.

Organize the [module data package](../07_research/secondorderalpha/data/README.md) with explicit dependencies, verified task records and common protected evaluations. Shared data have canonical IDs and one split registry across routes; no duplicated mixtures or test contamination. Data quality, as-of sources, out-of-sample evaluations and realistic backtests are requirements for both. Architecture, mixture, quantity and staged versus joint adaptation remain unresolved.
