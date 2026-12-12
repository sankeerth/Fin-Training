# Three linked analyses reconstructed

December11,2026. The user specifically authorized small end-to-end reconstruction and inference of likely indicator settings. This is actual numerical development work, not a market-model or trading-performance result.

## What was done

Selected SMH in the November15, November29 and December6 posts, using completed November13, November27 and December4 sessions. The same instrument avoids changing the test subject after seeing success. `design.json` records a small candidate set before history retrieval: SMA/EMA20/50/200 and Wilder/Cutler RSI7/9/14/21. November27 is the identification date; the other dates are transfer checks. All posts were already public and read, so these are development checks, not sealed holdouts. The five-session outcome summary was added for descriptive follow-through, not preregistered forecasting inference.

Retrieved three exact-date bars first, then483 bars for one instrument from2025-01-02 through2026-12-04, at Dolt commit `nt2anqhssk5t5u2k3f7t7rm1hdrqds3e`. A range query timed out; eight bounded exact-date batches worked within the original window/cap. The483 dates match the bounded regular-session calendar comparison, including the special January9,2025 closure; November27,2026 is a half session. OHLC ordering, positive finite prices, volume, unique dates and ordering pass local checks.

Source: [post-no-preference/stocks](https://www.dolthub.com/repositories/post-no-preference/stocks). Its selected repository declares CC BY-SA4.0; preserve that attribution/condition for this small sample, without extending it to unrelated project files or asserting upstream vendor clearance. Exact queries/response hashes are saved. Original vendor, full adjustment semantics, original-vintage availability and independent full-series validation remain unresolved. A bounded action query returned one2025 distribution and no splits in the selected table/window; this is not independent corporate-action completeness proof. Yahoo's small comparison request returned429 and was not retried.

Three bounded exact-URL Wayback CDX requests searched the publication day through the following day for these posts. All returned empty lists. This does not prove there were no captures under other URLs, or that an article was unpublished then. It leaves the original-version bound unresolved; current-page dates are not upgraded to as-of proof. Queries and responses are in `article_version_access.json`.

## Settings inference: quantitative results

| Setting | Identification/transfer evidence | Current conclusion |
|---|---|---|
| Daily SMA20/50/200 of close | November13/27 reproduce displayed values within0.005 dollars; December4 reproduces all three displayed numbers within0.005 after resolving the50/200 label pairing | Strong numerical support for these overlays in these snapshots |
| Wilder RSI14 on close |41.08765 versus displayed41.09 on November27;42.71171 versus42.71 on December4 | Strong support among declared candidates; no exact private-script identity claim |
| EMA alternatives | Material residuals across dates; no equivalent three-overlay fit | Weaker candidates for the observed overlays |
| Mansfield RS | Author names the method; histogram sign is visible | Method family supported; benchmark series, lookback/smoothing/scaling not recovered |
| Custom top/bottom tools | Colored stretch zones and later second indicator, no formula | Functional role observed; exact settings unestablished |
| Bull/Bear divergence labels | Appearance is consistent with TradingView RSI divergence highlighting | Plausible implementation family; pivot windows and exact script unconfirmed |

`chart_targets.json` preserves the original manual readings. December4 initially assigned the526.97/524.77 labels to50/200 in the opposite order. Raw candidate residuals retain that mismatch. Comparing the displayed **number set** identifies SMA50=524.7684 and SMA200=526.9667; this corrects a chart-reading assignment, not a fitted period change. Treat visual label pairing as less certain than numerical reconstruction. The chosen source series matches chart quotes, but the chart/provider feeds may share an origin; this is not proof of independent feed accuracy.

The [TradingView RSI documentation](https://www.tradingview.com/support/solutions/43000502338-relative-strength-index-rsi/) describes default length14, close source, RMA computation and optional divergence highlighting. The numerical matches add evidence beyond merely guessing defaults. [Moving-average documentation](https://www.tradingview.com/support/solutions/43000502589-moving-averages/) supplies the definitions used. A targeted public search found no exact author-linked script/settings disclosure. Generic similarly named scripts are not evidence that he uses them.

## Source → features → thesis → subsequent observations

### SOA-R1 — November15 post / November13 close

Close486.75 is below all three reconstructed SMAs. RSI14 is40.08005, with no RSI display target in this selected image. Using the supplied repair condition above524 and cancellation below473, repair remains unconfirmed at the cutoff. Our reconstructed read is a downtrend awaiting repair, with explicit cancellation; no numeric probability is justified.

The following Monday closes461.90, below473; no high in the next five sessions reaches524. The attempted repair is invalidated. **This is not a losing confirmed long trade:** its activation never occurred. Friday-to-Friday price change is−17.81%; next-Monday-open to the same end close is−14.65%, both descriptive quote ratios without costs/fills.

### SOA-R2 — November29 post / November27 close

The specified low pair reproduces the bullish divergence:

- November20: low396.85; RSI14=26.12628.
- November25: lower low393.88; higher RSI14=36.93500.

By November27, close440.06 exceeds the second-low candle's high422.97, satisfying the supplied aggressive trigger. It remains below all three SMAs. Our reconstructed read is improving momentum inside a downtrend, with partial confirmation and a393.88 cancellation reference; no established major trend reversal.

The next five sessions close above460 twice but never above480. The exact intervening **intraday** high for the stated November20/25 low pair is469.35; none of the five closes exceeds it. The meaning of a460–480 confirmation zone must therefore be fixed before scoring. December6's reference to clearing an intervening high on Monday does not match this specific low-pair/intraday-high definition: Monday closes449.22. A different pivot pair or closing-high rule may explain it; preserve the ambiguity instead of treating it as verified gold.

Friday-close to next-Friday-close is+0.166%; next-Monday-open to that end close is−1.195%. The difference illustrates why a Sunday publication cannot receive the preceding Friday's close as its execution price. Neither ratio is a strategy backtest. The cancellation level remains intact in this five-session window, even though the recovery stalls.

### SOA-R3 — December6 post / December4 close

Close440.79 is again below all three SMAs; RSI14=42.71171. The480 repair threshold is unconfirmed. The earlier support area and recent low are references, not guaranteed fills or probabilities. Our reconstructed read is a stalled bounce awaiting renewed confirmation. Later outcomes are outside the selected December6 source snapshot and remain unavailable here; they are not scored as misses or zero returns.

## What this establishes for training

We can reproduce important standard settings with strong evidence, verify a divergence, distinguish early from stricter confirmation, and preserve an invalidated setup. Those become concrete failure probes for the model. We cannot recover every custom script from a few screenshots, infer institutional flows from relative performance, or infer predictive skill from these hand-selected dates.

The late Bull label also needs a timing audit: a pivot-based script can draw a label at an earlier candle after later confirmation. For example, if an implementation requires five bars to the right of November25, it becomes knowable on December3, not November25. That is a conditional timing example, not an assertion that this author's script uses five bars. The model must distinguish a manual observation available earlier from a later automatic annotation.

## Reproduction and files

Run from the project root:

```sh
python3 -m unittest discover -s 07_research/secondorderalpha/reconstruction -p 'test_*.py'
python3 07_research/secondorderalpha/reconstruction/reconstruct.py
```

Four local numerical/leakage tests pass, covering hand-calculated smoothing, warm-up/degenerate series, appended-future invariance and scale/missing-session handling. These are separate from the existing30 evaluator tests and do not add model-performance cases to the canonical starter.

- `development_packets.json`: three model-input packets with only cutoff-appropriate historical values; **retrospectively reconstructed availability remains explicit**.
- `development_keys.json`: separately stored arithmetic/condition targets; explanation quality requires its own adjudication.
- `development_outcomes.json`: later observations, stored separately. Same researcher built these development artifacts; physical separation does not establish independent custody.
- `condition_audit.json`: transparent activation/cancellation and ambiguity checks.
- `calculation_results.json`: candidate residuals, input/code hashes and descriptive outcomes.
- `calendar_check.json`, access manifests and `smh_price_sample.json`: bounded data/provenance evidence.

These records are public development material, excluded from sealed comparisons and not automatically accepted into either training route. No language-model inference, SFT, paid access, portfolio replay or options return calculation ran.

For a later baseline runner, expose only `development_packets.json` and an allowlisted numerical-tool interface. Keep keys, outcomes, full-sample future rows and unrestricted current web access outside the model's input boundary. Hash model responses before evaluating. These already-public reconstructed cases measure source/number/condition handling; they cannot become a sealed historical forecasting test merely by hiding the local key file.
