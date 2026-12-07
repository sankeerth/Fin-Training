# Data design and annotation

## Separate datasets by purpose

1. Durable domain text for an optional continued-pretraining experiment.
2. Instruction demonstrations for concepts, tool use, extraction, analysis and abstention.
3. Point-in-time decision episodes with explicit horizons and observation boundaries.
4. Outcome labels for forecasting and economic evaluation, stored separately from decision inputs.
5. Preference pairs for measured behavioral errors, if needed later.
6. A locked evaluation collection excluded from all training, synthetic generation and retrieval indexes used during training.

## Source contract

Every acquired record needs source ID, provider record ID, instrument identifier, event time, publication time, first available time where known, ingestion time, revision or vintage, timezone, license, and content hash. Store observed_at, decision_at and outcome_window separately. Maintain delisted instruments, ticker changes, corporate actions and historical universe membership.

Not every source supplies every timestamp. Unknown availability is a quality flag; it must not silently become the event date. Macro series need release vintages; news needs original publication and update history; fundamentals need filing acceptance time and subsequent amendments. Do not derive historical features from today's restated values.

## Episode schema

Include episode ID, split ID, security ID, decision_at, horizon, then-available market snapshot, indicator values and definitions, release or news references, options snapshot when relevant, portfolio context when used, allowed actions, evidence-based demonstration, uncertainty, tool calls and a separate outcome label. No future outcome text in the as-of input or purported ex-ante rationale. Mature outcomes can be separate supervised targets; explicitly retrospective educational tasks have a distinct time mode and cannot be counted as historical forecasting evidence.

Forecast labels can include forward excess returns at prespecified horizons, realized volatility, barrier outcomes, adverse excursion and drawdowns. Labels must reflect executable timing and any assumed entry/exit rules. Options labels require contract-level prices, spread assumptions, expiry, corporate adjustments and exercise/assignment treatment.

## Annotation strategy

Use deterministic code for arithmetic, timestamps, payoff grids and schema validation. Use domain reviewers for event interpretation, causal overclaims, conditional reasoning and proposed-action validity. Teacher-generated demonstrations are candidates, not truth; audit samples and disputed cases. Track reviewer agreement and rubric changes. Do not bulk-label before piloting the rubric.

Include no-trade, stale news, conflicting evidence, missing chains, illiquid contracts, earnings gaps, revised macro numbers and indicators that disagree. Avoid labeling every price rise as a good buy or rewarding confident retrospective stories.

## History policy

Use long stock and macro history for regime diversity and stress tests. Compare recent-only, broad-history and recency-weighted training where coverage permits. Do not force obsolete market mechanics into current execution assumptions. Options, timestamped news, consensus forecasts and intraday data have different history and access constraints. Broad 50-year multimodal coverage is not assumed.

ALFRED explicitly preserves release and revision periods: [official documentation](https://fred.stlouisfed.org/docs/api/fred/alfred.html). SEC provides filing submissions and XBRL APIs: [official documentation](https://www.sec.gov/search-filings/edgar-application-programming-interfaces). CRSP describes long US stock history and persistent identifiers: [research products](https://indexes.morningstar.com/research-data-products). OptionMetrics describes historical options prices and Greeks: [products](https://optionmetrics.com/data-products/). Exact product coverage and rights require qualification.

## Which records become which training examples

| Input source | Derived task | Target/label | Quality gate |
|---|---|---|---|
| Official CPI/jobs release and prior vintage | Extract values and explain revisions | Typed fields, units, dates and cited conditional implications | Match source table; actual and revised prior are separate; missing consensus stays missing |
| Filing/earnings release and earlier filed comparator | Revenue/margin/guidance comparison | Verified calculation plus source spans | Fiscal/calendar periods, units, filing acceptance and restatements checked |
| Qualified contemporaneous articles on one event | Reconcile reporting and conflicting interpretations | Attributed claim/evidence table and concise uncertainty | No later update or outcome included; syndicated duplicates grouped |
| Qualified education/research | Concepts and assumption-sensitive comparisons | Original questions with independently verified solutions | Do not paraphrase excluded evaluation text; permissions and source correctness checked |
| Historical bars and corporate-action records | Indicators and conditional setups | Tool calls, reproducible values, plausible alternative interpretations | Formula/parameter/adjustment/session convention fixed; no future bars |
| Historical options chain plus scenario | Compare stock, call/put and spread exposures | Valid legs, payoff limits, pre-expiry uncertainty and liquidity checks | Quote freshness, bid/ask, multiplier, expiry, dividends and deliverables checked |
| Decision snapshot with fixed future horizon | Probabilistic forecast | Outcome in separate label table; probabilities scored properly | Entry timing, overlapping horizon purge, total returns/cost convention fixed |
| Reviewed scenario with several feasible actions | Structured recommendation or abstention | Human-reviewed conditional proposal, evidence and invalidation conditions | Feasibility and uncertainty before outcome; no unique optimal trade assumed |
| Failing baseline answer | Correction or preference pair | Corrected result and explicit error category | Objective checks first; independent adjudication for judgment |

## Labeling workflow for a smaller model

First inventory source records and select a stratified pilot covering capabilities, eras, sources, horizons and hard negatives. A worker extracts structured fields and evidence spans without inventing missing values. Code checks numbers, units, identifiers, times and contract mechanics. A reviewer checks interpretation and disagreements; keep rejected examples with reason codes outside the accepted training set. Only then expand the same recipe. Review all critical failures and a random accepted sample so confidence is not based only on easy examples.

Suggested record states: discovered, access-qualified, normalized, automatically-checked, reviewer-accepted, quarantined, excluded. Store worker/model version, prompt version, original record hashes, transformations, validation results and reviewer identity/version. For an unlabeled domain-text experiment, no trade labels are needed. Extraction labels can often be checked against source tables. Economic outcome labels are generated deterministically from qualified data. Preference/action judgments require the most expert care and should be added only when they address observed failures.

Maintain coverage by capability and error type rather than committing to fixed mixture percentages now. Choose a small number of independent examples per stratum, inspect errors, then use learning curves to allocate more data. Do not overwhelm sparse options/abstention examples with millions of generic sentiment/news rows. Compare each source family's added value by ablation before scaling it.

## Distinguish forecast sources

Market survey consensus, a published statistical nowcast, the model's own forecast and delayed-release staff projections are separate fields with separate availability. Store forecast_provider, generated_at, published_at, target_period, measure/units, methodology version and public_at_decision. Never fill a missing CPI consensus field with a GDPNow number, staff projection or latest revised actual. Free model forecasts can supply legitimate named baselines while consensus remains unavailable.

## What needs human labeling, and what does not

| Training/eval product | Needed label | Preferred producer |
|---|---|---|
| Optional domain-text adaptation | No buy/sell label; source relevance and quality metadata | Worker extraction plus sampled review |
| Factual/mechanical SFT | Verified answer, units and cited evidence or calculation | Deterministic checks/source extraction, with reviewed exceptions |
| Interpretive SFT | Supported conclusions, assumptions and acceptable alternatives | Qualified teacher draft plus domain adjudication |
| Tool-trajectory SFT | Valid tool calls/observations and correct end state | Frozen environment plus independent checks |
| Preference stage | Audited material ordering, ties/both-bad retained outside pairs | Blinded reviewers; judge triage only after calibration |
| Deterministic reward tasks | Correct reference and a qualified checker | Independent solver/reviewer; policy cannot access keys |
| Forecast training/eval | Resolved outcome and precise target/maturity contract | Deterministic labeling from qualified data; teacher probability stored separately |
| Trade-policy economics | Full state transitions, costs and realized ledger | Qualified replay/forward engine; reviewer assesses prior reasoning separately |

The [24-task preparation menu](worker_specs/07_post_training_data.md) and [unfilled record template](post_training_record.template.json) are deferred references. Follow the ordered roadmap: diagnose untouched-model failures before selecting a bounded corrective-data job. This replaces vague instructions to label all financial news. Unknown probability is not a missing annotation that a worker should guess; a real outcome is one realization, not its true generating probability.
