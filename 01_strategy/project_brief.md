# Project goal and scope

## Confirmed requirements

- Develop an open-weight model with strong expertise in US stock, ETF and index swing and position trading and their common options strategies.
- Understand technical indicators, price and volume behavior, market regimes, financial news, earnings, company announcements, inflation, employment, and monetary policy.
- Include directional options, spreads, and other commonly used strategies; the user's reference is strategies available on Robinhood. Exact platform availability is a later verification task, not an assumed fixed list.
- Holding periods may range from days to several months. Longer holds are valid; no fixed 2–20-day limit was accepted.
- Start with one model; compare additional models and training methods using common evaluations.
- Require strong evaluations, backtesting, and eventually forward paper trading.
- Consider 50+ years of history where appropriate, without requiring every modality to cover the same dates.
- Catalog source metadata and links; do not download or read entire datasets now.
- Use the assistant primarily for strategy and judgment, conserving tokens and avoiding bulk work.

## Available resources and deferred matters

Two RTX PRO 4000 GPUs share one desktop; one RTX PRO 6000 is in a different desktop. Machines have roughly 32–64 GB RAM and at least 2 TB SSD. Exact GPU editions and memory are unconfirmed. Runtime configuration, hardware debugging, account balance, and drawdown budgets are deliberately deferred.

## Definition of success

A model that gives accurate, grounded, temporally valid analysis; uses calculation and retrieval tools correctly; expresses calibrated uncertainty; and contributes incremental decision value beyond simple trading rules and non-LLM predictors. Financial returns must be evaluated separately after costs and under realistic assumptions. No profitability target is assumed.

## Capability curriculum

Market mechanics and corporate actions; trend, momentum, mean reversion, volatility, breadth and relative strength; event and macro interpretation; evidence synthesis; options payoffs, Greeks, volatility surfaces, term structure, skew, assignment, exercise and expiry; trade selection, sizing inputs, exits, abstention, and portfolio interactions.

Indicator coverage should be systematic, not a promise to learn every named indicator. Start with distinct indicator families and test whether additional indicators add information.

## Expanded source and research priorities

Confirmed 2026-12-04: research is authorized to begin. Maximize credible free and openly usable resources before paid acquisition. Include bloggers and individual sources, explicitly The Kobeissi Letter. Investigate existing free Yahoo article corpora, archive access and GitHub implementations. Plan source-specific preparation for later smaller-model execution. Broad discovery and selective implementation review are underway; completeness is not assumed.
