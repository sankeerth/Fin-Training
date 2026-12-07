# Worker specification: equity history and lifecycle qualification

## Bounded assignment

Do not build a whole-market panel yet. Qualify candidate free price and reference sources against a deliberately small lifecycle basket. Source discovery is not evidence of coverage. Start with source IDs S061/S062/S103/S105 and original company/exchange records; paid S001/S106/S104 remain comparison candidates only. Do not purchase access, silently switch vendors or infer complete history from a current ticker list.

Deliver a metadata/quality report and a small permitted sample only. The strategy owner selects later bulk work. Record inaccessible endpoints as inconclusive; do not bypass restrictions.

## Required schema and distinctions

Use stable internal security_id and listing_id, effective-dated symbol/exchange mapping, raw OHLCV, adjustment factors with definitions, corporate-action references, source snapshot/revision, bar session/timezone, source creation time, captured_at, and quality status. A company CIK identifies a registrant, not every distinct share class or security. A current vendor symbol can be an alias covering earlier symbols; it must not become a historically available text feature.

Preserve raw, split-adjusted and total-return-adjusted states separately. If reconstructing raw OHLC from rounded adjusted fields, quantify reconstruction error. Do not copy another pipeline's column names without verifying their semantics. Never reconstruct raw volume by guesswork; validate source conventions against a known split.

Point-in-time means several things: historical membership, then-known metadata, original versus revised observations, corporate-action timing and executable prices. A table labeled point-in-time may satisfy only some. Capture these as separate fields/checks.

## Pilot basket

Select at least one independently documented case for each: ordinary split, reverse split, cash dividend, special dividend or spinoff, ticker change, recycled ticker, merger consideration, bankruptcy/OTC transition, delisted ETF and two share classes of one issuer. The analyst should choose actual cases and primary references before fetching bars. Include ordinary unaffected control windows. Small samples can overlap cases, but report the overlap.

For each use observations before/after the action and a reference event record. Verify issuer/security identity, session alignment, price/volume scale, adjustment continuity and action announcement versus effective date. Do not drop difficult cases merely because their free endpoint fails.

A disappearing final bar is not a terminal economic payoff. Document suspension, OTC transition, cash/stock consideration, liquidation recovery or unresolved outcome. Record how the engine will value/close the position without silently liquidating at a stale last trade or zero. Do not use one generic delisting-loss haircut as ground truth.

## Cleaning acceptance rules

Validate unique security/session rows, finite values, nonnegative prices/volume, high/low consistency, session calendars and duplicates. Flag implausible jumps for action/source investigation. Quarantine a suspicious observation with a reason and preserve the original; do not delete the entire security because it collapsed. Report coverage both before and after exclusion so bad-data filtering cannot hide bankruptcies.

Check within-security scale-invariant transforms separately from cross-security absolute levels. A future constant multiplicative split factor cancels in some ratios, but that does not make all retrospectively adjusted columns historically safe. Dollar thresholds, share-volume levels, absolute strikes/barriers, rounded reconstruction and event-window adjustments need their own treatment. Historical options use as-traded underlying/contract units and official deliverables, not today's fully adjusted stock series.

Do not filter historical stocks on current exchange/sector metadata or eventual delisted status. Sector classifications and market capitalization require as-of versions and share-count conventions. Security-type filtering must explicitly preserve the requested ETF universe while distinguishing ETFs from operating-company stocks; do not inherit another project's common-stock-only universe.

## Coverage and deliverables

Report requested and obtained securities/sessions; missing reasons; source dependencies; effective/announcement/capture dates; each price convention; unresolved terminal outcomes; disagreement with independent references; and disposition by capability. Current Nasdaq directories can support forward snapshots, not a verified 50-year universe. Community mirrors need their manifest start, gaps and source hashes audited before historical use.

The [community cleaning handoff](https://github.com/tenicho/data-cleaning/blob/main/AGENT_HANDOFF.md) supplies useful adjustment/identity warnings, but its current pipeline uses paid Sharadar and acknowledges current exchange attributes and exclusions that may remove real collapses. Its completeness claims are not accepted here without independent evidence. The [snapshot project](https://github.com/supermodo/us-markets-timemachine) supplies capture-design ideas; no archive continuity has been measured.

Deliver source_manifest, lifecycle_checks, coverage_by_case, rejection_log, transformation definitions, tiny validated outputs and a recommendation: sufficient for numerical engineering, sufficient for a bounded historical strategy, or inadequate for a broad survivorship claim. No broad strategy result may be inferred from this pilot alone.

## Additional free-source leads and adjustment contract

S121 supplies community membership/lifecycle QA leads and a public-release route; compare a few named cases, not its entire lake. Its author explicitly marks carried/no-trade days and exit gaps. Preserve those flags. S122 is an adapter reference, not a historical data warehouse. A Form 25 filing can identify an administrative event; it does not by itself establish the full security universe, actual last tradable price or terminal cash/stock recovery.

For every derived price store the provider's original basis, corporate-action inputs, reconstruction version, observation date, factor-effective date, source availability basis and retrieval time. `known_at` must apply to the specific value, not be copied from the underlying bar after later actions modify it. Keep economic total-return labels separate from as-traded execution prices and absolute-level features. A reproducible adjustment is not automatically contemporaneously observable.

## yfinance prototype controls

If using this optional client, explicitly pin/version auto_adjust, back_adjust, actions, repair, keepna, interval, start/end and timezone settings. The inspected adjustment helpers are not interchangeable price bases; verify same-basis OHLC before indicator calculation. Do not equate auto_adjust=False with raw historical prices. The selected history path replaces missing volume with zero; retain original provider missingness or record that it has been lost. Keep repair output separate from original observations with an audit trail; no repair behavior was qualified here.

The [current download documentation](https://ranaroussi.github.io/yfinance/reference/api/yfinance.download.html) describes exclusive end dates and interval-dependent timezone behavior. Day bars can have timezone-naive labels; a session date is not an 00:00 UTC tradable observation. Convert using the exchange session/calendar and explicitly defined bar availability. A documented default lookback or period=max does not prove every ticker has that history. Validate first/last rows and action fields in the lifecycle pilot, not only ordinary surviving tickers.

## Additional lifecycle and factor candidates

S147 Open Source Asset Pricing offers released signals/portfolio returns; rebuilding them has paid-input dependencies. Pin a release and inspect one documented signal before a bounded column-selective read. Verify units, month-end lag, publication/selection history and revisions. These are optional factor controls, not a substitute for security-level prices, fills or event availability. Do not install its client or run the entire builder for this pilot.

S148 pitindex supplies candidate membership, not contemporaneous sector metadata or exact change dates in every case. Keep effective dates separate from revision-detection bounds. Reject use of current enrichment as historical sector features; audit post-event ticker aliases. Its runtime may mix cache and bundled inputs, so freeze every actual input/hash rather than citing only a package version.

S149 is a US delisting lead list, not comprehensive survival data. S150 supports prospective archive design; inspect its actual start and gaps before accepting intervals. Its fiscal-period dividend reconstruction cannot supply daily ex-dividend total returns. Do not repeat the project's broad assertion that every reference directory is government public-domain data.

S151 has separate discovery, event-helper and firm-month/CSV handling paths. The inspected helper substitutes losses/recoveries and a neutral unknown merger payoff. These are policies, not observed outcomes. Before reuse, trace the exact path and retain observed, assumed and unresolved value statuses. Later filings can help resolve labels but cannot become earlier decision features. Report sensitivity to unresolved exits rather than selectively dropping them. S152 remains a paid scope comparison only.

S224 supplies another concrete bounded quality-pilot candidate: `data/equities/market/sp500/daily_bars.parquet` at Jansen revision `9f1f645aef3c8c93cadb495246f9769556d31c66`, publicly listed as 8,621,364 bytes. The case-study README states AlgoSeek redistribution permission with source attribution. Qualify the actual data notice and payload schema before inclusion; do not infer that MIT code covers all data. Its described 2017–2021 window and 633-stock study universe are not decades-long survivorship-safe coverage. Options-surface data are separate and not established free. No file was downloaded in this research check.

## Review-driven first ETF label qualification

For the proposed SPY pilot, preserve a stable instrument ID and prohibit pre-inception rows. Use S252 issuer definitions to distinguish NAV, bid/ask midpoint and official exchange close. A fund-performance table is not our target-price series. The saved issuer-route probe lists three workbook endpoints with HEAD 200; contents/ranges remain uninspected. Qualify only the needed distribution/action fields and cross-check against actual price-source semantics before constructing labels.

One tiny Yahoo chart request returned 429; one dated Stooq CSV request returned404. These are request failures, not absence-of-history evidence. Do not evade limits, rotate identities or silently replace the target with another instrument. Record route/status and choose an approved source/ordinary later access attempt with explicit ceilings.

Target total-return construction must state cash versus reinvestment treatment, ex/pay dates, fees and adjustment factors. Preserve original close/actions and transformation versions. A common future rescaling can cancel in return ratios; that does not make every adjusted absolute price, dollar feature or current action file valid as of the decision. Verify each feature/label transformation rather than asserting all adjusted data is either safe or leaked. Current distribution amounts are outcome/accounting data once known, not future-known input features. Report gaps, duplicates and source disagreements rather than forward-filling them away.
