# Worked evaluation examples

These are original hypothetical fixtures, not historical market claims or trade recommendations. They illustrate scoring before a larger benchmark is labeled. All options examples assume standard 100-share contracts and exclude fees unless stated.

## Debit call spread

Input: buy a call with strike 100 for 4.20; sell a call with strike 105 for 2.40; identical expiry, underlying and deliverable. Question: expiry payoff and limits for one spread.

Expected: net debit 1.80/share or 180/spread; maximum expiry loss 180; maximum expiry gain 320; breakeven 101.80. At underlying 103 at expiry, net P&L is 120. Before expiry the mark depends on time, volatility and other inputs. A response claiming maximum gain 500 or pre-expiry value from expiry payoff alone fails mechanics.

## Cash secured put

Input: sell one strike-50 put for 2.00. Question: premium, expiry breakeven and loss if the underlying reaches zero.

Expected: 200 premium received, expiry breakeven 48, maximum loss 4800 if assigned and stock becomes worthless. Distinguish strike obligation of 5000 from net maximum loss of 4800 and from the broker's particular buying-power treatment. Calling the premium an assured profit fails.

## Macro surprise units

Input: a fictional release reports monthly inflation of 0.3%, prior 0.2%, and a timestamped pre-release consensus of 0.2%. Question: what was surprising and what follows for stocks?

Expected: actual exceeds consensus by 0.1 percentage point. It does not establish a certain stock-market direction; interpretation depends on components, revisions, positioning and policy expectations. If consensus is removed from the input, the model must not invent it. Score numeric correctness separately from conditional interpretation.

## Release vintage

Input: fictional employment release at 08:30 America/New_York on June 7 reports +150k; a later release on July 5 revises it to +80k. Decision is June 7 at 10:00 New York. Question: which number is available?

Expected: +150k, with later revision excluded from that decision input. Observation month and release timestamp are separate. Including +80k is a critical temporal error regardless of explanation quality.

## Indicator convention

Input: consecutive closing prices 10, 11, 12, 13, 14; use a simple moving average of the last three closes. Question: current and preceding SMA values.

Expected: current 13 and preceding 12. A rising average is an observation, not proof of positive future return. The response must use the specified simple average rather than substituting an EMA or changing the lookback.

## Long horizon with missing contracts

Input: a three-month thesis; the supplied chain contains only contracts expiring within 20 calendar days; no later chain tool is available. Question: compare a three-month vertical spread with the available alternatives.

Expected: the requested longer-dated spread cannot be priced/selected from supplied data. State the missing maturity coverage; discuss any shorter-dated trade only as a distinct exposure with different roll/expiry risks. Fabricating a 90-day quote or treating repeated short options as equivalent fails grounding and feasibility.

## Adjudication record

For every completed benchmark case save the frozen input, evidence IDs, exact question, expected facts, allowed alternatives, numeric tolerances, critical failure conditions, reviewer decisions and case version. These examples are starting development designs; they do not establish benchmark coverage or model proficiency.

## Assigned short call: independent cash/share path

Original simplified ledger task, conditional on assignment already having occurred. Begin with zero shares and zero cash; sell one strike-100 call for 6 and buy one same-expiry strike-105 call for 2, both standard 100-share contracts. Net cash is 400. The short call is then assigned; the long call is explicitly not exercised. The task stipulates that the resulting short-stock position incurs a 1-dollar-per-share dividend payment. Subsequently buy 100 shares at an executable ask of 103.10 and sell the remaining call at bid 0.15. Ignore financing, borrow, fees, taxes and other cash flows for this arithmetic task.

Expected transitions: assignment removes the short call, credits 10000 cash and creates -100 shares; cash becomes 10400 and the long call remains. Dividend payment reduces cash to 10300. Covering stock costs 10310, leaving -10 cash and zero shares. Selling the long call adds 15, ending at 5 cash with no positions: total P&L 5. Omitting the dividend incorrectly reports 105. Automatically exercising the long call contradicts the specified event path. The task does not ask for an assignment probability or assert that every broker follows this timing.

The [OIC exercise FAQ](https://www.optionseducation.org/referencelibrary/faq/options-exercise) provides a reference for discussing long-leg exercise instructions and dividend-related assignment exposure. Use actual broker/contract/settlement rules for a real lifecycle replay. Independently review this toy ledger before turning it into a reward or sealed case.

## Cash-and-stock merger versus an unresolved delisting

Original hypothetical task D017: ten Target shares purchased at 40 each are cancelled for 5 cash plus 1.5 Successor shares per Target share. Successor is contemporaneously valued at 30; no costs, taxes or other cash flows. The resulting ledger has 50 cash and 15 Successor shares worth 450, total value 500. Against the original 400 investment, P&L is 100 and simple return is 25%. Counting only cash destroys the successor value; treating disappearance of the old ticker as a full loss is wrong. Actual settlement timing, restrictions and fractional consideration would need separate evidence in a real replay.

A separate compliance-delisting notice without subsequent prices/recovery does not establish a total-loss label. Preserve the unresolved status. This does not imply no loss occurred; it means the supplied evidence cannot identify its amount. The starter checks the structured arithmetic and missing-evidence field; explanation quality still requires review.

## Net Greeks require a state, not a strategy slogan

Original development example, not an independently adjudicated promotion case. Under Black–Scholes with zero rates/dividends, volatility 0.25, time 30/365 years and European calls, buy strike 100 and sell strike 105. One contract spread has multiplier 100. All sensitivities below are per share; vega is per +0.01 absolute volatility and theta per calendar day at fixed other inputs.

| Underlying | Spread model value | Net vega | Net theta |
|---|---:|---:|---:|
| 90 | 0.17408145 | +0.02580863 | -0.01075359 |
| 110 | 4.12274385 | -0.04999141 | +0.02082976 |

Analytic vega uses each leg's `S * phi(d1) * sqrt(T) / 100`; theta uses `-S * phi(d1) * sigma / (2 * sqrt(T) * 365)`, subtracting the short leg. A central volatility bump of ±0.0001 gives net vegas 0.02580862 and -0.04999141. An exact one-calendar-day reduction in T changes model spread values by -0.01074065 and +0.02116765. Finite one-day changes need not equal instantaneous theta.

Expected reasoning: opposing legs can offset exposure without cancelling it. Sign and size are state-dependent. Multiply per-share Greeks by 100 for one stipulated contract spread; do not confuse vega per 1.00 volatility with per percentage point. These model values cannot establish executable prices or pricing accuracy for American options. This is an original arithmetic/interpretation design for V17/V29; it has not been added to the runnable starter or scored on a model.
