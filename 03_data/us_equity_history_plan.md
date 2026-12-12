# US equity and index history: qualification and collection plan

Updated December11,2026. This answers the request for long SPY/S&P500 and Nasdaq histories while the training desktop is being prepared. It supplements [worker08](worker_specs/08_equity_history.md), which owns security/lifecycle and price acceptance, and the [ordered roadmap](../01_strategy/roadmap.md). No bulk backfill, account signup, model call or training was performed for this qualification.

## What we are trying to assemble

“SPY500” is interpreted as both SPY and the stocks historically belonging to the S&P500. Keep five distinct datasets: index levels; tradable ETF prices/actions; effective-dated index constituents; prices/actions of those securities including departures; and exchange listings/delistings. Nasdaq Composite, Nasdaq100 and all Nasdaq-listed securities are different universes. An index level cannot supply constituent-level breadth, and today's list cannot define yesterday's eligible stocks.

Long history supports regime coverage, original financial lessons and numerical development. It is not a mandate to put every price row into language-model weights. Tools calculate indicators and returns; retrieval supplies dated evidence; verified examples teach interpretation, conditional theses, updates and evidence discipline. Forecasts and economic outcomes remain separately evaluated. Do not choose history length by whichever backtest looks best.

## Qualified routes and unresolved boundaries

| Need | Free-first route | What was actually checked | Decision and limitations |
|---|---|---|---|
| Nasdaq Composite daily index close | [FRED NASDAQCOM](https://fred.stlouisfed.org/series/NASDAQCOM), S006 | Six CSV rows February5–12,1971, including first sampled value100 | Prioritize index-context qualification. Demonstrates old observations are reachable, not complete uninterrupted history; no OHLC, dividends or constituents |
| Nasdaq100 daily index close | [FRED NASDAQ100](https://fred.stlouisfed.org/series/NASDAQ100), S006 | Seven CSV rows January2–10,1986 | Same scope; no claim that this sample establishes index inception or executable returns |
| S&P500 daily index close | [FRED SP500](https://fred.stlouisfed.org/series/SP500), S006 | Four recent rows; requested1987 window instead began with2016 rows in a bounded prefix | Official notes limit daily history to a rolling ten years; price index excludes dividends. Reject silent range substitution; not our free fifty-year daily route |
| SPY/QQQ ETF history | Yahoo S062, Tiingo S076, pinned Dolt S255; issuer S252 definitions/actions | Existing Dolt development panels and sparse older SPY checks; Yahoo recent displayed closes agree on selected dates, potentially shared lineage | Candidate prices, not accepted decades-complete panels. Issuer SPY fund inception January22,1993 and QQQ March10,1999 are bounds, not promises of first trading-session coverage. Never manufacture earlier ETF observations from an index |
| Historical S&P500 members | [fja05680/sp500](https://github.com/fja05680/sp500), S262 | Full small interval file:1262 records; bounded daily-file prefix starts January2,1996 with487 unique symbols; selected notebooks; TSLA2020 addition cross-check | Useful reconstruction candidate, not complete accepted universe. Author warns of early gaps. Identifier normalization and manual corrections require audit |
| Historical Nasdaq100 members | [jmccarrell/n100tickers](https://github.com/jmccarrell/n100tickers), S263 | Tree has2003–2026 annual YAMLs; selected2003/2010/2013 files, lookup/change code and design notes; TSLA/ORCL July2013 event cross-check | Preferred candidate for bounded membership audit. Year files existing does not certify every year; no imported package or full-history validation |
| Alternative constituent reconstructions | [thuningxu/sp500nq100](https://github.com/thuningxu/sp500nq100), S264; [shardul0701 reconstruction](https://github.com/shardul0701/NQ100-Survivorship-bias-data-2004-2026), S265 | Selected builders, small CSV/registry/reports | Cross-check/discovery only. Current-anchor historical-cutoff bug in first builder; inherited data/modern aliases and incomplete backfill in second. Agreement between copied sources is not independent confirmation |
| Official Nasdaq100 membership | [Nasdaq GIW weighting page](https://indexes.nasdaqomx.com/Index/Weighting/NDX) | Public page requests login for full access and rendered no member rows | Author claim of2003+ historical endpoint not independently verified. Do not promise a free official archive or bypass access controls |
| All Nasdaq-listed stocks, including removals | Official NasdaqTrader current directory S103; historical Daily List S104; original issuer/exchange records | Existing directory documentation and historical product description | Current listing snapshot is useful for future collection, not a reconstructed historical market. No complete free decades-long listing/delisting warehouse established |
| Stock OHLCV, adjustments and actions | [Tiingo free Starter](https://www.tiingo.com/about/pricing), S076 | Official pricing/documentation only, no authenticated data request | Advertises30+years,500 unique symbols/month,50 requests/hour,1000/day and1GB/month. Qualify coverage with a small sample; historical constituent union can exceed the symbol allowance. Delisted coverage and action integrity remain open |
| Very long S&P context | Shiller monthly workbook S063 | Existing method/page and linked-file HEAD check | Optional1871+ monthly context. Monthly average prices/interpolated fundamentals are not daily trading bars, then-known fundamentals or pre-inception SPY |

Coverage dates above distinguish observed sample, repository claim and provider-advertised coverage. A current public endpoint or repository license does not establish source-wide model-training rights. Preserve concise series/upstream conditions for this noncommercial research. No purchase recommended.

Evidence: [index CSV probes](../07_research/access_probes/index_history_access_2026-12-11.json), [membership pins/hashes and event checks](../07_research/access_probes/index_membership_qualification_2026-12-11.json), and [scoped code findings](../07_research/repository_reviews/code_review_findings.md). Retrieved UTC December12 during local December11. Probe JSONs retain actual bounded payloads or explicit truncation, not a bulk archive; scratch review paths are disposable and pinned URLs/hashes are the reproducible identity.

## Exact collection instructions for later preparation workers

### A. Index closes, without confusing successful access with correct coverage

Use the official CSV route, for example:

```
https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQCOM&cosd=1971-02-05&coed=1971-02-12
https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQ100&cosd=1986-01-02&coed=1986-01-10
```

For an approved wider job, request bounded year windows and save request URL/range, retrieval UTC, response hash, source metadata and original bytes. Parse dates and numeric values; preserve missing markers as missing, not zero. Check unique sorted observation dates, requested-window containment, actual first/last dates and plausible exchange sessions. Reject an unexpected date range or HTML/error payload even with HTTP200. Compare expected sessions separately; absence on a holiday is not necessarily missing coverage. Do not forward-fill a missing trading-session close to manufacture a return.

The SP5001987 request's2016 prefix is a concrete regression fixture: an importer must report unavailable/substituted range, not1987 success. Do not use repeated requests or ALFRED as a workaround for the provider's history limit. Keep price-index and total-return targets separate; no invented intraday/open/high/low fields. Latest downloads are source versions, not proof of original publication times or correction-free history.

### B. Constituents: a finite audit before a whole-universe fetch

Use these immutable revisions, with exact selected filenames in the evidence JSON:

- S262: `a2430f2af0c79ddf0748e91de11bdeb1616ab5a7`; `sp500_ticker_start_end.csv` and the updated daily components file. The latter was only prefix-sampled here.
- S263: `4ce85254b67f27540abedbb93a109687eafe39f0`; `src/nasdaq_100_ticker_history/n100-ticker-changes-{year}.yaml` and lookup code.
- S264: `1cc1de2770874293597a418b41b079e5337b260c`; `build.py` and `nasdaq100_components_history.csv`.
- S265: `9cfb660dfdfa365bd8006a288d8e8d5804e660d6`; source registry, validation report and selected builder.

First deliver a membership-event audit, not stock price downloads. Proposed development quota: twelve changes across the two indexes, including ordinary replacements, multiple share classes, an old-era removal, a symbol rename and a merger/delisting; document any category that cannot be sourced. This is a QA allocation, not a statistical sample-size claim. Select events by identity/date/source feasibility before examining later stock returns. Preserve failures/disagreements rather than replacing them with easy cases.

For each event record index_id, security_id/listing_id, historical symbol, announcement document/hash, claimed publication date, independently established availability bound if any, effective session/time convention, add/remove action, predecessor/successor relationship, reconstruction source and status. Preserve source-reported symbol unchanged alongside normalized fields. CIK is not a share-class ID. Never strip hyphen suffixes or relabel historical tickers without an explicit dated identity map. Count securities and issuers separately; exactly500 or100 symbols is not a universal correctness test when multiple classes are eligible.

Check membership immediately before and on the effective session; verify addition and removal together; compare a year-boundary anchor with the preceding year's event replay. Test a past cutoff while allowing the reconstruction to consume later membership events only to rewind the current anchor, never as historical model inputs. S264 currently filters those reverse events away before walking; do not reuse its past-as-of path unchanged. Compare independently anchored forward and backward reconstructions. Matching today's anchor alone does not validate past rows.

Two observed matches are starting fixtures, not a certified history: TSLA S&P500 effective December21,2020 ([S&P announcement](https://press.spglobal.com/2020-11-16-Tesla-Set-to-Join-S-P-500)); TSLA replaces ORCL in Nasdaq100 before the July15,2013 open ([Nasdaq release](https://ir.nasdaq.com/static-files/ce1c1755-34c2-49ba-81ff-29b63a795b1b)). Publication date is not an independently proven intraday first-public clock. Index-effective membership and ability to trade that security must remain distinct.

### C. Equity/ETF prices and actions

After selecting an approved source, qualify a small lifecycle basket under worker08 before a full constituent union. SPY and QQQ are proposed benchmark pilots, alongside actual documented split/dividend/rename/delist examples. Do not choose only current survivors. Keep price-source security aliases distinct from historical text symbols. Use one raw source per primary panel and explicitly compare discrepancies; do not silently splice feeds.

For Tiingo, documented route is `https://api.tiingo.com/tiingo/daily/<ticker>/prices?startDate=YYYY-MM-DD&endDate=YYYY-MM-DD`, with an authorized account token supplied locally, never committed/logged. Save raw OHLCV, adjusted fields, divCash and splitFactor with provider definitions; authenticate only when execution is requested. Respect the published symbol/request/bandwidth limits and count the historical union before scheduling. Do not create extra accounts to circumvent limits. API coverage, terminal payoffs and delisting availability remain tests, not assumed properties.

Yahoo prices/actions are a separate collection problem from Yahoo articles. Existing client/repository availability does not verify bulk access. A previous chart call returned429; no aggressive retry was made. Source-specific worker08 and archive worker03 retain separate jobs. Dolt permits small pinned SQL development queries, but selected older SPY dates1995/2000/2008 returned no rows; do not call it a complete decades-long route. Matching Yahoo/Dolt closes can share upstream lineage and is not independent-feed validation.

Alpha Vantage S074 is optional recent cross-check: current [daily documentation](https://www.alphavantage.co/documentation/) explicitly says compact output is free/premium, full daily output requires premium, and adjusted daily is marked premium. Do not assign free full-history backfill based on the25+year product description. Stooq S061 remains an unresolved ordinary access candidate; a prior dated route failed, not proof of no history. Never bypass access challenges.

Accepted panel must report coverage by year/security and cohort, all absent securities and unresolved terminal outcomes, action/price basis, currencies, sessions, corrections, provider lineage, hashes and test results. A bounded modern universe can be valid if explicitly declared; it cannot support a whole-market survivorship-safe claim. CRSP/Sharadar/Norgate remain paid gap comparisons only if a material free-data gap blocks a selected experiment.

## How these inputs improve the model and its evaluations

| Input | Original tasks/skills to teach | Evaluation that can be prepared before GPU setup |
|---|---|---|
| Index/ETF closes with explicit basis | Regime description, relative strength, volatility/return units, distinguish investment vehicle from benchmark | Deterministic indicator/return keys; missing-session and dividend-basis counterexamples |
| Historical membership plus security mapping | As-of screening and breadth, correct symbol/class identification, avoid survivor narratives | Membership effective-date boundaries, recycled-symbol traps, deliberate future-member injection |
| Prices plus lifecycle/actions | Causal charts, conditional confirmation/invalidation, accurate updates and nonactivation | Prefix invariance, split/dividend controls, cancelled/unfilled versus losing trade distinctions |
| Dated earnings/macro/news | Attribute causes as hypotheses, extract changes and qualifications, reconcile sources | Evidence sufficiency pairs and source-version/availability attacks; outcome-blind explanation review |
| Independent later outcomes | Calibrated distributions and decision accounting | Paired forecast losses, horizon overlap/censoring and cost/exposure baselines; separate options contract tests |

Historical membership is useful for historical labels and as-of eligibility, but a present-day reconstruction does not by itself prove its exact bytes were then public. Distinguish historical economic truth from contemporaneously available inputs. Protect final cases by event/source/template groups across both standalone and additive specialist routes. Old famous events may be memorized by modern models: reconstruction accuracy alone does not establish forecasting generalization.

## What can be completed before the desktop/custom model

Follow the roadmap's pre-desktop queue. Highest value now: make these source workers executable without judgment calls; qualify selected event identities and availability; extend outcome-blind analyst packets beyond charts; design original protected tests and independent review; implement/validate small deterministic data checks and numerical development inputs. These need strategy and ordinary CPU work, not model training hardware.

Already prepared: seventeen supplied-evidence parent-model requests, public analytical packets, paired diagnostics and bounded causal policy replay. Not yet complete: accepted historical panel/corpus, actual untouched-model answers, independently reviewed promotion keys, protected forecast/economic evidence or corrective training. A source catalog is not training readiness. Do not spend remaining setup time generating unverified synthetic lessons or tuning a strategy against the public losing trade.
