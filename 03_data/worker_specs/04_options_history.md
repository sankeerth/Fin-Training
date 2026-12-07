# Worker specification for free options history

## Start with direct provider inventory

Inspect [OptionsDX FAQ](https://www.optionsdx.com/faq/) and product variants. The FAQ confirms a free checkout route without billing information. Determine which exact year/frequency variants are free before any account interaction. Account creation or accepting terms is a user step unless separately authorized; do not purchase a nonzero variant. Public product pages reviewed in research listed SPY 2010–2023, QQQ 2012–2023 and AAPL 2016–2023, but not every listed variant is established as free.

## Schema

Record provider, contract ID, underlying security ID, quote timestamp/timezone, expiration, call/put, strike, bid, ask, last, volume, open interest and its as-of time, IV and Greek conventions, contract multiplier, deliverable and adjustment metadata. Retain original fields and hash. Distinguish index and ETF options. Use the provider's definitions for all numeric units.

## Pilot checks

Check missing/crossed/negative/stale quotes, expiry consistency, strike/expiry breadth, long maturities, corporate actions and known split cases. Report coverage by underlying, date, DTE and moneyness. A near-dated chain cannot support a months-long options evaluation merely because the underlying has years of prices. Missing Greeks may be computed only with documented inputs/models and must be marked derived.

Validate spread cash flows and standard/adjusted contracts with deterministic fixtures. Compare an options research engine and independent payoff calculations before any return claim. Unrealized P&L, assignment and commissions must be tested separately from terminal payoff.

## Other candidates

DoltHub is now directly queryable in a bounded browser test; broad coverage, provenance and rights still need qualification. A cryptographic hash verifies file identity, not source legitimacy or market accuracy. Prefer direct-provider free data where suitable; record coverage gaps before considering paid fills. Do not generate a synthetic option chain and present it as observed history.

## Converter caution from code review

The public options_portfolio_backtester converter is SPX-specific: underlying and generated roots are hardcoded and open interest is filled with zero. Adapt symbol handling using verified source metadata; preserve unknown open interest as missing, and validate actual contract IDs/deliverables. Never apply the example unchanged to ETF or single-stock files.

## Additional provider schema findings

The [OptionsDX field definitions](https://www.optionsdx.com/option-chain-field-definitions/) show quote/expiry Unix times and a DTE example of 196.18, despite wording that mentions hours. Independent arithmetic using the documented timestamps gives 196.184 calendar days (4708.417 hours). Verify units from timestamps rather than copying the label. This is an illustrative documentation check, not a test of all files. The listed fields also do not establish historical open interest or adjusted-deliverable identifiers; preserve unknowns.

Browser inspection confirmed a displayed $0.00 price with the SPY 2023 End of Day variant selected. This is product-page evidence, not a completed checkout/download or measured file coverage. A later settled UI state also displayed $0.00 for SPY 2010 End of Day. Intermediate years and other frequency combinations need their own verification; 2010 minutely returned no matching product. Do not infer that every listed year/frequency combination exists or is free.

The browser also displayed $0.00 for SPX 2023 End of Day and retained a zero price after selecting 2010 End of Day and allowing the page to settle. The correct provider SPX URL is https://www.optionsdx.com/product/spx-option-chain/ (singular chain). No order, account or file acquisition occurred. End-of-day price evidence is now sufficient to prioritize a later bounded download/quality pilot; completeness, actual maturities and adjusted contracts still need file-level verification. Do not apply the provider's illustrative 16:00 expiry convention universally to AM-settled index series.

## Contract-reference and benchmark follow-up

Use [OCC Information Memos](https://infomemo.theocc.com/infomemo/search) for contract-specific lifecycle evidence. The public search distinguishes posted and effective date and offers a CSV link; no export was invoked. OCC's site-update notice says information memos remain for all years, but archive completeness has not been measured. Memo [47509](https://infomemo.theocc.com/infomemos?number=47509) illustrates AAPL's 2020 split: contract-count factor 4 and strike divisor 4 while the new premium-dollar multiplier remains 100 and deliverable remains 100 shares per new contract. These different multipliers must not be collapsed into one generic multiplier field. The memo is marked updated; retain superseding versions and availability limits.

[Cboe settlement pages](https://www.cboe.com/index_settlement_values/) distinguish weekly/month-end/quarterly series and expose a year selector, but dynamic historical values were not inspected. Qualify actual SET/series rows independently; current close is not a substitute. [Cboe strategy indices](https://www.cboe.com/us/indices/dashboard/put/) can supply benchmark methodology, subject to actual data access and backfilled/live-period checks. Index returns are not option-chain observations or our strategy's realized fills.

The linked OptionsDX SPY CSV sample endpoint was inaccessible through the research tool. No sample records, expiries or historical file quality were validated. Zero displayed product price remains a narrower finding than successful data acquisition.

## DoltHub bounded access finding

Direct public v1alpha1 SQL requests succeeded without login for `SHOW TABLES`, `DESCRIBE option_chain`, two sample rows and one date/symbol expiry aggregate. The default response identifies branch `master`, not an immutable commit. The actual table has date, act_symbol, expiration, strike, call_put, bid, ask, vol and five Greeks; no inspected fields identify quote time, volume, open interest, deliverable or multiplier. Numeric values arrive as JSON strings and nullable fields must remain missing. Do not assume `vol` means trading volume; establish its provider definition.

`SELECT * FROM option_chain LIMIT 2` returned A call/put rows dated **Saturday 2019-02-09**, expiring February 15. For that observed date/symbol, an expiry aggregate returned 6-DTE and 34-DTE expirations only. A separate SPY/2024-01-02 query returned zero rows: that is a missing specific snapshot, not evidence that SPY or 2024 is absent. Do not silently shift Saturday dates to Friday or infer execution at either day's close. First establish snapshot/quote availability semantics with maintainer documentation or cross-source comparison.

The [new replication lead](https://github.com/GlebSoftware/American-Option-Pricing-Around-Scheduled-Earnings-Announcements/blob/main/data/external/README.md) documents an author-selected April 2025 commit and a clone/export route. Treat its counts and data provenance as author-reported until checked. Query only a tiny observed chain at a pinned revision; do not clone/export here or scan the full database through thousands of API calls. The initial browser navigation took unusually long; prefer one bounded request with explicit timeouts during later worker implementation.

## Independent long-expiry lead for OptionsDX

[An NTNU-authored pricing study](https://www.aimspress.com/article/doi/10.3934/math.20251193) reports using OptionsDX SPX EOD observations for 2011–September 2023. Its indexed empirical table reports TTM extending beyond two years before filtering, and up to approximately two years after. This strengthens the long-expiry lead; it does not verify today's zero-price files, timestamp semantics or completeness. A later worker should inspect a small selected file's actual expiry histogram and compare sampled quotes independently. Do not inherit its missing-value/moneyness/TTM exclusions as universal cleanup: rare long-dated or far-strike contracts are part of our requested scope. Quote-pricing error and profitable prediction remain different evaluations.

## Volatility context and target-construction pilot

S133 supplies official [Cboe daily VIX/VXO links](https://www.cboe.com/tradable-products/vix/vix-historical-data/); no files were acquired. Index history, methodology publication and live dissemination dates are different fields. Qualify old-versus-new methodology and backfilled periods before historical inputs. VIX is a calculated index, not a spot position executable at the index level. Do not infer option chain prices or physical future variance from this series alone. Keep this as context for equities/options rather than expanding our trading scope to volatility futures.

S134's Oxford-Man official indexed notice says the Realized Library is no longer available; direct page access failed through the tool. Do not write a worker instruction that assumes its old download still works. A mirror is a new qualification task, not automatically equivalent. For daily-data targets follow the exact [forecast contract](../../04_evaluation/forecast_evaluation_contract.md); for intraday measures independently audit estimator, overnight contribution and missing bars. Retain target-construction versions and raw-input lineage.

## Free hosted replay versus local training data

S158/S159 list free QuantConnect cloud data access, with paid local downloads. Qualify account/compute/use details before a later run; no account setup is part of this assignment. Treat this as a possible independent engine/data comparison, not a free local training warehouse. Distinguish the market dataset from the daily universe's model-derived Greeks. Freeze exact roots, update/availability convention and filters; do not inherit a sample's 0–90 DTE selection as our horizon limit.

Proposed later hosted pilot: independently checked mechanics first, then a few registered stock/ETF/index-option episodes across short and long maturities. Compare cash/positions/fill and settlement ledgers to an independent oracle; preserve missing-contract and lifecycle cases. Resolve allowed action/model integration and output retention before exporting anything or sending hosted raw quotes to an external model. Do not use logs or results as a route around local-data terms. Registered action descriptions based on independently available evidence may be a simpler comparison interface, if permitted. No run has occurred.

S160's free indicative feed is derived, and its trades are described as delayed derivatives; actual OPRA access is subscribed. Store exact requested/resolved feed and provider event timestamps. API bar pagination is symbol-first: a first page dominated by one symbol does not establish missing other symbols. Preserve page tokens and requested/returned contracts. Current documentation begins history in February 2024; do not copy an old repository's different date or free-NBBO claim.

S161 aggregate put/call ratios support context only after category/exchange/publication checks. They do not identify whether every put was bought directionally or supply historical contract fills. S162's displayed options schema is OHLCV without bid/ask; stock preview and broad author counts are not option-file validation. Begin with provenance and tiny metadata before any large Parquet query.

S163 is an unresolved landing-page lead: documentation/API routes were not established. It explicitly describes simulated minute option curves; never treat those as observed intraday quotes. S164's inspected capture prototype selects only two near expiries/narrow strikes, uses a SPY-derived center and loses provider quote times; it is not a swing/long-maturity corpus. S165/S166 are paid comparison leads only. No subscriptions, keys, accounts, API calls or bulk files were acquired.


## Public-sample access update

The current SPY product page still links `https://www.optionsdx.com/wp-content/uploads/2021/03/spy_sample-1.csv`. A single ordinary HEAD request returned 406; no sample rows, alternate-identity requests or checkout occurred. Preserve this as an access failure, not absence of data or a license finding. Exact zero-price product variants previously observed remain separate product-page evidence; no new file-level DTE/quote quality claim is justified.

## Repository identity and immutable read correction

A later direct `dolt_docs` read verified a CC BY-SA 4.0 LICENSE declaration. The selected committed head was `57nc856if0ef7qlf3lq99nd7pk7ncf9u`; its license text SHA256 is `23ee78c8bae49cf08ea2f0c84945c66b987ebe4520881fb51b3dad4fb43d07c2`. This closes the earlier direct-license-declaration check, not upstream provenance or quote quality. A generic operational AGENT document in the branch working state was treated as source content and not followed.

Putting the commit hash in the v1alpha1 URL path returned400/ref-name invalid. The verified alternative keeps the ordinary `master` endpoint and specifies `AS OF '57nc856if0ef7qlf3lq99nd7pk7ncf9u'` on the queried table. The pinned documentation query succeeded and returned only the license, unlike the earlier working-state document query. Preserve the SQL and response hash: endpoint `commit_ref: master` alone does not describe the selected table snapshot. Pin every table in a join separately. Verify any later data query against its exact approved commit; no chain was read in this documentation check. See dolt_documentation_2026-12-06.json and the official [history-query reference](https://www.dolthub.com/docs/sql-reference/version-control/querying-history/).

## Structure coverage must count absent dates

The small [free-options-data-pipeline](https://github.com/DuiArte/free-options-data-pipeline/tree/120ac87c80720b6ba6c3c8a9a21b09e3d3f511ae) suggests checking all spread legs per expiry, rather than merely counting strikes. Reuse the idea, not its result claims or downloader defaults. Its current stress checker groups only dates present in the cache and skips an entirely missing stress window without failing the final success message. Its Friday/Saturday/Thursday fallback also does not establish when quotes were tradable. No code was executed here.

Build the expected opportunity/calendar table independently, then left-join actual snapshots. Report absent window, absent date, unavailable expiry, unavailable leg, invalid quote, ambiguous clock, and missing exit/assignment state separately. An all-empty stress panel must fail coverage; a missing week must not disappear from the denominator. Require both legs at compatible known quote times, sensible bid/ask and strike ordering, correct roots/deliverables and registered execution assumptions. Check entry, holding marks, rolling/closing, expiry and assignment independently. A valid entry does not imply a valid path. Cache keys include revision, original snapshot date, schema and extraction version; a partial cached week is not complete merely because it exists.

Use relevant preregistered stress windows and ordinary controls; do not infer prevalence from stress-only sampling. Extend to calls/puts, common spreads and the requested long maturities rather than adopting this repository's21–45DTE put-only slice. Missing-data bias can inflate or reduce a strategy result; do not describe every incomplete-data return as an upper bound or infer that more complete data can only worsen it. Author-reported COVID coverage and strategy performance remain unreplicated.

Two further pinned, date/symbol-indexed aggregates now refine actual SPY coverage: 2019-02-09 has13/27/48calendar-DTE expiries (22rows each); 2023-10-06 has14/28/49DTE expiries (54/50/50rows). Each query returned three expiries below LIMIT16. These are table-row counts, not unique OCC contracts or evidence that all listed strikes are present. The second date matches one public BLS development release, but quote-clock alignment is unqualified. Neither sample supports a months-long/LEAPS chain claim. This does not prove longer maturities absent elsewhere. A pinned SHOW CREATE confirms primary key(date, act_symbol, expiration, strike, call_put), enabling bounded equality probes. Do not expand this to a whole-table scan. Preserve the missing long-maturity and deliverable fields in the gap report. Exact SQL/response hashes are in dolt_spy_expiry_sample_2026-12-06.json and dolt_pinned_schema_2026-12-06.json.

## VIX file-schema qualification

S133's linked current CSV is now reachable through a bounded prefix read at `https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv`. A Range request returned200 without Content-Range; only2048bytes were read, so do not call this a verified byte-range service or full-file hash. The first three rows are1990-01-02/03/04 and each repeats its close in OPEN/HIGH/LOW. The source page describes daily closing values. Those column names do not establish historical intraday extremes: do not compute range-based volatility/ATR or intraday fills from these samples. Exact prefix hash/header/rows are in cboe_vix_schema_2026-12-06.json.

Keep the old OEX-based VXO and current SPX-based VIX distinct, including methodology introduction, backcalculation and live-publication dates. Historical calculation is not proof of then-known availability. An index level is not an executable underlying fill or a quoted option contract. Match implied-variance horizon/annualization with the physical target;20trading sessions is not automatically30calendar days. This is an optional volatility-context qualification, not an added active strategy or a free option-chain substitute. Full-history gaps, file revisions and historical information timing remain unverified.

Discount-rate inputs require their own convention/time audit; see worker02's S010/S257 section. Treasury par yields, continuous zero rates and effective annual yields are not interchangeable. A public1–30year fitted curve does not automatically qualify a one-month option rate, and a weekly-posted historical fit is not a same-day contemporaneous feature. Keep a synthetic fixed-rate mechanics fixture distinct from a real historical pricing input.
