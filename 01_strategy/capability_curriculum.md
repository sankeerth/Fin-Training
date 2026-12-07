# Capability curriculum for US stock and options trading

## Teaching objective

Train a grounded financial analyst and decision assistant, then test whether its contribution improves forecasting and trading. A model can learn correct mechanics without learning a profitable policy. Each capability below has its own training examples and evaluation; none is satisfied by fluent market commentary.

The active diagnostic/training order is defined by the roadmap; the curriculum below is the long-term coverage map, not a requirement to train every capability before the first experiment.

This is proposed curriculum version 1, informed by the repository and source survey on 2026-12-04. [FinDAP](https://github.com/SalesforceAIResearch/FinDap) offers a useful capability-to-data-to-evaluation design precedent. Our curriculum adds trading horizons, event timing, executable decisions and options lifecycle tasks specific to this project.

## Capability map

| ID | Capability and scope | Teaching format | Evaluation evidence |
|---|---|---|---|
| C01 | Market mechanics: sessions, order types, corporate actions, symbols, liquidity, delistings | Concept questions and tool-grounded examples | Correct prices/quantities after splits; reject impossible fills |
| C02 | Indicator families: trend, momentum, mean reversion, volatility, volume, breadth, relative strength | Defined formula, calculated inputs and conditional interpretation | Independent numerical checks and held-out indicator combinations |
| C03 | Company events: earnings, guidance, offerings, buybacks, dividends, M&A, regulatory developments | Source-backed event extraction with attribution and dates | Structured field accuracy, correct source and release availability |
| C04 | Macro: CPI, PCE, payrolls, unemployment, claims, GDP, FOMC, rates | Release comparison and conditional sector scenarios | Distinguish level/change, actual/consensus/prior/revision and timing |
| C05 | Evidence synthesis: source reliability, contradictions, rumors and missing evidence | Several documents with a concise supported conclusion | Evidence precision, contradiction handling and calibrated abstention |
| C06 | Forecasts: return direction/distribution and volatility by horizon | Explicit horizon, timestamp and proper scoring objective | Calibration, discrimination and error versus simple predictors |
| C07 | Options mechanics: payoffs, Greeks, volatility, skew, term structure, expiry | Deterministic problems plus interpretation | Payoff grids, sensitivity checks, units and expiry versus pre-expiry distinction |
| C08 | Strategy matching: long calls/puts, covered calls, cash-secured puts, verticals, collars, straddles/strangles, butterflies/condors, calendars/diagonals | Scenario plus then-available chain and constraints | Leg consistency, exposure, feasibility, tradeoffs and no-trade cases |
| C09 | Position management: exits, rolls, thesis invalidation, earnings/dividend exposure, assignment | Sequential episodes with changed information | No hindsight, coherent updates, lifecycle and portfolio consequences |
| C10 | Portfolio reasoning: correlation, factor/sector exposure, overlapping trades and concentration | Structured proposals validated by deterministic engine | Exposure calculations and constraint compliance; risk limits selected later |
| C11 | Tool use: prices, calculations, filings, macro vintages and retrieval | Auditable calls and concise interpretation of returned results | Correct arguments, as-of filtering, no invented tool results |
| C12 | Epistemic discipline: uncertainty, freshness, causal restraint and refusal to guess | Missing/conflicting/stale inputs and counterexamples | Critical-error rate, selective accuracy, stable evidence use |

## Horizons and scope

Use separate horizon labels, initially proposed as 2–5, 6–20, 21–60 and 61–126 trading sessions. These are evaluation buckets, not mandatory holding periods or user-approved trading rules. Include explicit calendar dates for expiry and trading-session offsets for forecasts. Holding horizon and options days-to-expiry are different fields. Longer horizons can be added without changing the schema.

US stocks, ETFs, indexes and their options are now within the requested research scope. Global events may appear as inputs when relevant to US prices. Index levels are not directly purchasable stock positions; use an explicitly specified instrument for executable exposure. Distinguish cash-settled versus physically settled contracts, exercise style, AM/PM settlement and last trading dates. Do not equate SPX with SPY or assume all strategies/instruments are supported by a specific broker.

## Teaching sequence

1. Mechanics and numerical literacy, including tool delegation.
2. Event extraction and evidence timing.
3. Conditional analysis with contradictory and missing inputs.
4. Options mechanics and strategy comparison.
5. Horizon-specific forecasts and proposals.
6. Sequential management, portfolio interactions and abstention.

Mix prerequisite review into later stages and retain general reasoning/tool tasks. Start with a compact audited seed set and use failure analysis to decide additional data. No fixed million-example target is warranted yet.

## Data routing

Use official releases and filings for verifiable extraction; independently calculated indicator/payoff fixtures for numerical tasks; qualified education and research for concepts; as-of episodes for forecasting; and reviewed decisions for action proposals. Bloggers teach interpretations and competing views, not authoritative future-return labels. News sentiment is an auxiliary task, not a surrogate for expected return.

Do not train evaluation questions, answer paraphrases or same-event duplicates. Existing financial benchmark training splits can be candidates only after provenance and overlap checks; their held-out splits remain evaluation-only. Long historic text may support knowledge while being unusable as contemporaneous decision evidence.

## Indicator coverage and calculation contract

Represent indicators by families and parameterized definitions, rather than claiming an exhaustive finite list of every named variant. Initial families: trend/averages, momentum/oscillators, realized range/volatility, volume/flow, breadth, relative performance, market structure and option-derived measures. Teach what each measures, its assumptions and failure cases; evaluate conditional combinations and redundancy. An indicator is not independently established alpha because its formula is correct.

The [TA-Lib function catalog](https://ta-lib.org/functions/) is an implementation/reference candidate. Its [API documentation](https://ta-lib.org/api/) distinguishes computation alignment, lookback and display shifts; the [Python wrapper](https://github.com/TA-Lib/ta-lib-python) documents different missing-value behavior from some rolling libraries. Pin versions and compare explicit conventions. No library has been installed or run here.

Each tool registry entry should specify name/family, formula/version, parameters, price/volume inputs, adjustment convention, session/bar frequency, warmup, zero-denominator behavior, missing-data behavior, output units, computed_at and available_at. Preserve computation time separately from chart drawing position. Pivot confirmations, retrospective anchors and centered windows require explicit availability checks in our own implementations. Library-level causal claims do not validate the input data or our feature joins.

Examples to audit: Wilder versus simple-average RSI; ATR previous-close handling; population versus sample volatility; annualization/calendar conventions; VWAP session/anchor definitions; indicator revisions caused by corporate-action adjustment; option IV rank versus percentile; breadth using historical rather than today's constituents. The model should call a verified tool or state the missing convention instead of inventing one.

## Options strategy coverage and progression

Teach strategy structures, exposures, circumstances and management as separate skills. The [OIC strategy library](https://www.optionseducation.org/strategies/all-strategies-en) is a reference map; exact legs and cash flows determine the answer, not a strategy nickname. Curriculum coverage is broader than any single broker/account entitlement. [Robinhood's current advanced guide](https://robinhood.com/us/en/support/articles/advanced-options-strategies/) includes several multi-leg families; its [builder page](https://robinhood.com/us/en/support/articles/about-the-options-strategy-builder/) lists index-specific exclusions. Keep broker support in dated external metadata rather than memorized permanent model rules. No account has been checked or connected.

| Family | Capabilities to teach and score | Required evidence beyond a name |
|---|---|---|
| Long call/put | Direction, premium loss, delta/vega/theta and event timing | Executable quote, expiry, horizon and valuation assumptions |
| Debit/credit verticals | Correct leg signs, widths, premium, expiry loss/profit limits and interim marks | Same underlying/expiry, strike order, multiplier and bid/ask |
| Covered call / cash-secured put | Stock/cash obligation, capped upside and substantial downside; assignment | Full stock/cash book, dividend and exercise/deliverable metadata |
| Protective put / collar | Protection cost, floor/cap assumptions and residual exposures | Underlying shares plus exact hedge legs and dates |
| Long straddle/strangle | Two-sided move requirement, combined premium, IV change and time decay | Same-expiry legs and executable combined entry/exit prices |
| Butterflies / condors / iron variants | Sign/ratio recognition, asymmetric wings and exact payoff grids | Every leg, quantity and expiry; distinguish debit/credit orientations |
| Calendars / diagonals | Term structure, front-expiry event and long-leg residual value | Multiple expiries, surface/pricing assumptions and assignment paths |
| Longer-dated options / LEAPS | Horizon fit, carry, dividends, liquidity and volatility sensitivity | Actual available long expiries and quotes, not an assumed short-chain extension |
| Rolls / wheel-style sequences | Close/open cash flows, realized loss versus new exposure, stock acquired through assignment | Sequential ledgers and fresh contracts; a roll does not erase the original loss |
| Ratio / uncovered exposure recognition | Detect residual short legs, finite stock-to-zero put loss versus unbounded call exposure under standard assumptions | Net portfolio quantities, price-domain assumptions and explicit execution eligibility |

Progress from static expiry grids to pre-expiry quotes, then event/lifecycle scenarios and portfolio interactions. A 100-share standard contract is a supplied convention or verified metadata, not a universal truth. Index levels are not share inventory; cash settlement changes exercise/accounting paths. The option dollar multiplier, contract-count adjustment and deliverable package are distinct fields.

For mixed-expiry structures, do not reuse a same-expiry vertical's maximum-profit/breakeven formula. At front expiry the longer option still has model/market-dependent value. Evaluate supplied scenarios and missing assumptions explicitly. A high premium or distribution rate is not automatically a high total return; benchmark stock, cash and volatility exposures on comparable terms.

### Concrete version-sensitive indicator lesson

The official [TA-Lib release notes](https://github.com/TA-Lib/ta-lib/releases) report that v0.8.3 changed RSI on an unchanged input history from 0 to neutral 50, and v0.8.4 adds a configurable first-bar EMA seed while retaining SMA seeding by default. Thus a worker must record core version and settings, not only a formula nickname. This is a useful reasoning test: when two tools disagree, inspect convention/version/input alignment before declaring either output wrong. We have not installed or executed either release.

Proposed paired cases: explicitly supplied flat-history convention; same data with the convention omitted; and two versioned tool outputs with differing definitions. Score the first numerically, the second for identifying what is unspecified, and the third for explaining the disagreement from evidence. Preserve one-sided gain/loss, flat input, missing-bar and warmup cases in separate checks. This tests expert use of definitions rather than memorized library defaults.

### Macro interpretation beyond headline surprise

Use separately attributed policy, growth/cash-flow, discount-rate and risk-premium channels. The [Fed stock-market research overview](https://www.federalreserve.gov/econres/feds/the-effect-of-the-federal-reserve-on-the-stock-market-magnitudes-channels-and-shocks.htm) is a primary conceptual reference distinguishing policy shocks, reaction-function news and information about the economy. It is not a mapping from a headline number to a certain stock return.

Proposed original paired tasks: the same inflation print with different properly dated expectations/components; a policy change fully anticipated versus unexpected; a statement followed by materially new conference information; and a research-estimated supply/demand category with ambiguity. Score extraction, assumptions, alternative channels, update behavior and the explicit horizon forecast separately. Do not reward post-event rationalization or treat a fitted empirical sign as a timeless law. Event-window returns, swing returns and option profits are distinct outcomes.

## Book-based foundations and evidence transfer

The [66-title/edition catalog](../03_data/book_index.csv) and [book curriculum decisions](../03_data/books_and_curriculum.md) add coherent foundations to the source mix. Prioritize free OpenStax finance, probability, FPP3 forecasting, selected statistical learning and Palomar portfolio chapters. Options use current official mechanics first, with Hull/Natenberg/McMillan/Sinclair as separately qualified reference candidates. Murphy/Kaufman/Kirkpatrick-Dahlquist and practitioner books can organize C02 vocabulary; their strategy claims remain hypotheses.

Translate selected concepts into original checked tasks only after identifying a measured gap. Keep definitions, identities, model assumptions, empirical findings and heuristics distinct. Published exercises diagnose familiarity but cannot demonstrate sealed generalization. Validate unseen compositions with independent arithmetic, current contract evidence and chronological outcome scoring. Whole-book adaptation is an optional controlled branch, not a new default.

## C02 implementation and chart-time contract

Technical-analysis books introduce vocabulary; the model also needs exact implementation and availability semantics. S226–S228 add official TradingView temporal documentation, a selected StockCharts lesson and TA-Lib's function index. These are candidate references, not a full indicator corpus or proven strategy library.

| Registry family | Representative coverage to qualify | Required distinctions |
|---|---|---|
| Trend/smoothing | SMA, EMA, Wilder smoothing, WMA, MACD, DMI/ADX, Aroon | Seed/warmup, periods, adjusted input, non-equivalent smoothing and redundant signals |
| Momentum/oscillators | RSI, stochastic, stochastic RSI, ROC, CCI, Williams %R | Flat/zero-loss inputs, denominators, scale, signal line and oscillator versus forecast |
| Volatility/range | True range, ATR, Bollinger bands, Keltner channels, historical volatility | Gap treatment, degrees of freedom, annualization and realized versus implied |
| Volume/flow | OBV, accumulation/distribution, money-flow indicators, VWAP and anchored VWAP | Actual versus imputed volume, session/anchor, trade-weighted versus bar approximation |
| Levels/channels | Rolling highs/lows, Donchian, pivots, support/resistance rules | Prior-window versus including current bar; centered windows and confirmation lag |
| Relative strength/breadth | Stock/benchmark ratios, sector ranks, advance/decline, new highs/lows | Relative strength is not RSI; as-of comparison universe and unavailable cross-sectional inputs |
| Chart constructions | Candlestick features, Heikin-Ashi, Renko, ZigZag, Ichimoku | Synthetic versus tradable prices, developing/final bars, pivot confirmation and plot displacement |
| Options-derived context | IV level/rank/percentile, skew and term structure | Rank versus percentile, rolling lookback, exact contract/surface inputs and price versus physical probability |

This is a family-level preparation map, not a claim every named function is present in a selected package release. Preserve `computed_at`, `inputs_available_through`, `first_available_at`, `displayed_at` and final/provisional status where applicable. Formula parameters and display defaults belong in versioned metadata. Let numerical tools compute values; train the analyst to choose valid inputs, recognize limitations and interpret conditionally.

[TradingView's documentation](https://www.tradingview.com/pine-script-docs/concepts/repainting/) distinguishes historical/realtime behavior and confirmed higher-timeframe values. Its safe higher-timeframe pattern depends on both a historical expression offset and the appropriate lookahead setting; copying a flag alone is unsafe. Our broader rule is to use only information available at the decision, including whether a weekly/monthly bar has closed. A partial bar can be used when explicitly supported, but cannot be replaced later with its final high/low/close in a past input.

[StockCharts' Ichimoku lesson](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-overlays/ichimoku-cloud) describes displaced chart lines. A cloud drawn forward is calculated from existing observations; it is not an observed future price. A current close drawn backward as a lagging span cannot be read at that earlier chart coordinate as though it was then known. Similar care applies to retrospectively confirmed pivots and ZigZag turns. Chart position and first availability are separate clocks.

Preparation checks: calculate on a truncated input history and compare with the same prefix after adding future observations; investigate any change to a supposedly finalized causal output. Retrospective indicators are allowed only with explicit confirmation delay and must not rewrite earlier decisions. Test missing data, flat sequences, a split under matched bases, incomplete higher-timeframe bars, anchor selection and future perturbation. Independently validate computed values before using them as rewards. A screenshot with successful hindsight annotations is educational material until its construction and availability are qualified.
