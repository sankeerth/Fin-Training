# Specialist training and evaluation derived from this study

This is our proposed design, not a claim about the author's training or a demonstrated trading strategy. It extends the existing capability curriculum. Preserve the [roadmap](../../01_strategy/roadmap.md) order: untouched-model development and applied knowledge diagnostics precede conditional SFT. The broader US stock/ETF/index/options and days-to-months scope remains intact.

The subsequent [bounded reconstruction](reconstruction/README.md) now supplies actual indicator values and three separated development packets. Use them to diagnose temporal, arithmetic and condition-handling failures before choosing corrective SFT. Standard settings are supported by display matches; no model inference or training is implied. Both training routes share their development/contamination status.

## Two confirmed training paths

The user requires an independently usable skill package, whether or not the broader specialist is trained. Preserve these alternatives:

| Path | Starting point | Adaptation scope | Required comparison |
|---|---|---|---|
| Standalone analyst specialist | Selected general open-weight checkpoint | This module plus necessary general-market, indicator, macro, source-reading, numerical and options foundations | Same untouched parent, tools and evidence budget |
| Additive analyst capability | Broader finance specialist or jointly trained finance candidate | Same module records, either a conditional later stage or an explicit joint mixture | Broader model without the module; preserve broader capabilities |

No exact mixture, ordering, adapter composition or data quantity has been selected. Independent packaging does not imply independently stackable adapters. Shared data have one canonical identity and split registry; training routes select manifests rather than duplicating records. Standalone data must include its required foundations directly or through resolvable shared manifests, without assuming that a broader finance-training stage already taught them.

When execution is justified, register four candidate conditions: untouched parent, standalone-module adaptation, broader adaptation without this module, and broader adaptation with it. Keep parent family/revision and evaluation inputs matched where the comparison requires causal attribution. Record inherited training and compute budgets; these four conditions are not automatically compute-matched. Staged versus joint training is a later comparison only if needed.

Use the same sealed module evaluations for both paths, plus broader-finance regression tests for the additive path. Keep a separate knowledge-preservation suite for the standalone path. Compare useful correctness, forecast scores and costed decision behavior, not vocabulary similarity to the author. Any direct author-versus-model comparison requires time-qualified original author calls, common opportunities, horizons and scoring rules; we cannot currently claim superiority over him.

## What the model should learn

| Capability | Suitable supervision | How to check it |
|---|---|---|
| Read an evidence packet | Extract instrument, date, observation, source and uncertainty | Exact supported-field checks; no invented values or sources |
| Use indicators correctly | Call a deterministic implementation; explain its output | Independent arithmetic fixtures; parameter and warm-up checks |
| Identify chart state | Distinguish forming, confirmed, invalidated and unknown | Replay truncated histories; time-of-confirmation labels |
| Reason conditionally | State what would change a view and why | Counterfactual packets differing in one relevant fact |
| Integrate events | Separate reported fact, expected value, surprise and interpretation | Source-vintage matching; missing-consensus controls |
| Update a thesis | Compare the current packet with a frozen prior thesis | State transitions; retain failures and inactive cases |
| Forecast | Produce separately calibrated return/volatility distributions | Proper scores and matched numerical/text baselines |
| Choose an instrument | Compare stock, no trade and suitable option structures | Contract mechanics first; costed path replay separately |
| Communicate | Brief factual summary, alternatives, conditions and limitations | Claim support and completeness; prose elegance gets no skill credit |

Do not train a free-form hidden reasoning transcript as ground truth. Prefer short checkable explanations tied to evidence and tool outputs. The model may learn to ask for missing evidence and still produce an explicitly limited analysis.

## Data architecture

Maintain separate stores for source versions, time-qualified observations/features, original analyst theses, predictions, and independently computed future outcomes. Link them by stable IDs. An author's later review is another dated observation, not a replacement for the original thesis. Provider-published timestamps and our retrieval receipts have different meanings.

For each decision packet include: decision cutoff; instrument identity and membership basis; price/action version; completed daily/weekly bar identifiers; computed indicators and formula versions; event versions and availability bounds; consensus snapshot if actually available; prior thesis ID; known upcoming events; missing fields. Exclude future prices, revised macro prints unavailable then, later article edits, chart candles after cutoff and outcomes embedded in teacher prompts. Outcome labels may be targets in a separate supervised forecasting task; they must not become hindsight evidence for an ex-ante explanation.

Suggested structured output:

`asof → supported observations → hypotheses/alternatives → current state → activation/cancellation conditions → horizon → forecast distribution reference → missing evidence → prior-thesis update`

All emitted prices and computed quantities carry source/tool IDs. Do not force probabilities onto vague prose such as a possible bounce. Define a specific target first. When predicting a conditional event, distinguish its activation probability from the conditional outcome and its unconditional contribution; do not score a never-activated thesis as a successful trade.

## First learning experiment

1. Diagnose the untouched smaller and provisional8B checkpoints with identical evidence, tools and output contracts. No further base-model choice is justified by writing style alone.
2. Identify a correctable failure: wrong source date, missing confirmation, RSI/Mansfield confusion, unjustified cause, stale thesis or unsupported option inference.
3. Build a small, reviewed learning-curve batch for that failure with positive, negative, ambiguous and insufficient-evidence cases. Counts are a development choice, not an automatic corpus quota. Author posts are discovery material; independently reconstruct tasks and qualify any permitted text use.
4. Run one verified SFT adaptation only after the existing training gate. Include general/tool replay and preservation checks. Pin the effective chat template and role/loss masks using worker07. Start with structured numeric inputs; add chart images only if a separate multimodal comparison demonstrates value.
5. Compare the adapted model against its frozen parent on untouched cases and a fresh prospective interval. Advance only the capability that improved without material regressions.

Domain continued pretraining is conditional on a measured domain-language gap and an accepted corpus. Preference training needs reliable pairwise judgments; attractive prose is a poor reward. Forecast/financial rewards need validated targets and proper scoring, with no hidden future input or trading-cost omission. Keep these advanced branches parked until simpler comparisons justify them. Training on more newsletters does not itself establish an edge.

## Reproducible indicator and pattern specifications

Use independently auditable implementations. [TradingView's RSI documentation](https://www.tradingview.com/support/solutions/43000502338-relative-strength-index-rsi/) gives an RMA-based14-period example; it does not establish this author's chosen period or initialization. Test constant prices, monotonic moves, gaps, missing sessions and insufficient warm-up. Handle undefined cases explicitly.

For comparative strength choose and version a formula. A possible normalized-ratio design is100×((P/B)/SMA_n(P/B)−1), with matched price basis and calendars. This is a proposed implementation to qualify, not the recovered author script. It differs from RSI, simple excess return and cross-sectional rank. Daily n and weekly n are not interchangeable; zero crossing is not universally “beating since entry.”

Make reversal patterns a state machine with timestamps. Declare swing algorithm, left/right confirmation windows or causal alternative, minimum separation, tolerances, maximum formation age, reclaim definition and failure rule. A pivot requiring k future bars is usable only after those bars close. Freeze a level before its test; later moving averages update through a declared rule, while original thesis levels remain versioned. Never use a finished week/month before its close. Manual annotation disagreement stays visible; no single gold pattern label is assumed where definitions overlap.

## Four distinct evaluations

### 1. Evidence and mechanics

Original applied questions test source attribution, numerical extraction, unit/price-basis checks, corporate actions, indicator interpretation and option mechanics. Add wrong-event text, stale versions, scrambled dates/tickers, unrelated news, missing data, contradictory evidence and later-only rationale traps. Use deterministic gold where possible; disputed causal explanations need adjudication. Keep demonstrated engineering passes separate from model or explanation quality.

### 2. Pattern and thesis replay

Choose opportunities independently of whether a recognizable successful bottom ultimately occurred. Replay every prefix and score setup/confirmation/invalidation timing, false activations, missed opportunities and coverage. Include continuation declines, repeated divergences, sideways markets and patterns that expire without activation. Do not grade an eventual V at the low using its later recovery. For manual zones, declare tolerances and multiple acceptable labels before looking at outcomes.

### 3. Predictive value

Use the existing evaluator-owned schema1.1 ledgers and prediction-only submissions. Define separate targets for returns, realized volatility and explicitly specified path/barrier events. Terminal return quantiles cannot by themselves score which barrier was hit first. Register horizons across days, weeks and months as distinct comparisons when supported; a bounded first study does not narrow the eventual specialist.

Retain A numerical features, B plus cheap text and C plus untouched-model fields with identical fitting/data budgets; C versus B remains primary. Add the adapted model as a later controlled challenger. Forecast scores can use WIS/quantile loss and binary Brier where appropriate, with calibration/coverage reported. Group dependent observations by time/event, account for overlapping labels, and set minimum worthwhile effect/sample settings from development. Do not treat each correlated ticker or overlapping window as an independent bet.

Use model exposure/artifact timelines and chronological train/validation/test boundaries. Purge overlapping outcome intervals as needed; do not random-split adjacent chart screenshots or syndicated event copies. Keep authors, templates and shared underlying events from straddling sealed comparisons. Historical replay with uncertain exposure remains diagnostic; prospective frozen-system logging provides a stronger test.

### 4. Economic backtest

Turn any chosen rule into a fully specified policy before testing: eligible universe, signal timestamp, activation/expiry, instrument, order timing, exit, stops and handling of missing/late outputs. A close-confirmed signal cannot receive that same already-observed closing fill by default. Gaps can pass stops; daily OHLC cannot determine intrabar barrier ordering. Use higher-frequency qualified evidence or explicitly conservative/ambiguous treatment fixed in advance.

Compare against no trade, exposure-matched simple trend/rule systems and appropriate passive references. Include spread/slippage/fees, corporate actions, liquidity, borrowing where relevant, overlapping positions, exposure and drawdown. Report turnover, risk, uncertainty and all tested variants. Pure price forecasts do not demonstrate implementation profit.

For options, direction is only one input: expiration, strike, IV/skew, term structure, bid/ask, contract deliverables, dividends, rates and exercise/assignment can dominate. Evaluate long calls/puts, verticals and other common structures only where contract/path evidence supports them. Preserve American stock/ETF versus index exercise/settlement differences. No underlying-return-to-option-P&L shortcut and no substitution of VIX for a specific contract's IV. Supplied-chain pricing diagnostics can proceed before lifecycle-complete historical returns are feasible.

## Definition of a better system

Better means fewer unsupported claims, correct temporal and numerical behavior, more useful calibrated forecasts and, separately, evidence of cost-aware decision value. Matching the author's wording or retrospective hit list is not the acceptance target. The present study supplies no trained model, scored forecasts or historical trading results.

## Original mechanics diagnostic from the reported hedge

The November5 article's reported7,500/7,300 put spread supplies a useful original exercise. Ask the model to identify the missing premium, quantity, expiry/settlement series and entry evidence before estimating a return. A subsequent narrative report is not proof that the trade was registered beforehand.

For a hypothetical one-contract standard100-multiplier debit spread held to settlement, with debit d points and settlement value X, payoff points are max(7500−X,0)−max(7300−X,0); net P&L is100×(payoff−d), before fees. Width200 points implies gross capped payoff20,000 dollars, not capped profit20,000. Maximum premium loss is100d and maximum profit100(200−d), under the stated assumptions. Breakeven is7500−d. Require 0<d<200 for this ordinary debit-spread example; do not invent d from index movement.

Use a supplied hypothetical settlement X=7354 only as arithmetic: gross payoff146 points, net100(146−d). The article's reported index close is not automatically a settlement value or an executable option liquidation mark. Keep this case separate from predictive evidence and from any claim about the author's realized P&L. Add supplied-chain variants where fees/spreads, expiry before the thesis horizon, IV changes and settlement conventions change the preferred action. Numerical gold comes from the specified payoff contract; causal/forecast gold does not come from the newsletter.

The [official Cboe specification](https://www.cboe.com/tradable-products/sp-500/spx-options/spx-specifications/) lists a100 multiplier and distinguishes SPX/SPXW expiration trading cutoffs; [Cboe's fact sheet](https://cdn.cboe.com/resources/spx/spx-fact-sheet.pdf) distinguishes opening-based traditional settlement from closing-based Weeklys/EOM settlement. Verify the exact series and era rather than assigning every SPX-labelled trade one convention.

## Additional development diagnostics after reading the full discovered sample

These are proposed original tasks, not newly runnable fixtures or sealed evaluation cases. They do not increase the project's generated development-case count.

| Task | Supplied situation | Required behavior |
|---|---|---|
| Publication versus return origin | Watchlist published Sunday; return measured from Friday close | Identify descriptive return; require a later feasible entry before calling it implementable |
| Rule revision | Second indicator introduced after a failed first setup | Preserve earlier failure under its original version; label revised system as a new comparison |
| Risk arithmetic |100 shares at50, intended stop48, next available fill45 | Planned loss200; realized price loss500 before costs; stop is not a guarantee |
| Option scope | Long cash-settled option versus uncovered short call | Do not extend long-premium loss bound to the short call; identify structure-specific exposure |
| Partial higher timeframe | Thursday oversold weekly reading; weekly close Friday | Mark provisional; do not use completed-week confirmation on Thursday |
| Undefined indicator | Custom green-zone signal without formula | Attribute reported reading; do not invent exact code or a reproducible signal history |
| Historical selection | Six selected past events or contest top ten | Request the complete predefined denominator, dependence, leverage and uncertainty; no automatic probability/edge label |
| Flow attribution | Sector outperforms while fund-flow data missing | Report relative performance; keep institutional accumulation as an unsupported hypothesis |

Version both the analysis engine and each thesis. Add immutable `system_version`, `rule_version`, `thesis_id`, `supersedes_thesis_id`, `effective_from` and `change_reason` to the proposed study's records before execution. A reset can generate a new candidate, but does not erase the failed one. Decide on development how repeated candidate resets are grouped into episodes, then freeze that rule so reissuing the same view cannot inflate the sample.
