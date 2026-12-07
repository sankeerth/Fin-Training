# Worker specification for macro releases and vintages

## Scope

Proposed pilot of CPI, employment, PCE and FOMC tasks. Use official BLS/BEA/Fed releases plus ALFRED vintages. The official [real-time-period guide](https://fred.stlouisfed.org/docs/api/fred/realtime_period.html) describes realtime_start and realtime_end; omitted values default to current information, which is unsuitable for historical as-of replay.

## Collection contract

Create separate release-event and observation-vintage tables. Store series ID, observation period, unit, seasonal adjustment, value, source, vintage date, precise public release time when known, fetch time and source hash. API keys remain outside logs. Partition by series and vintage/time range within documented limits; checkpoint completed partitions and keep empty/error results distinct.

Do not substitute today's revised BLS/BEA values for original releases. Join an observation to a decision only when its release was publicly available then. A date-only vintage needs a conservative documented rule or an exact release timestamp for intraday tasks. Record changes to release schedules and data definitions.

## Expectations and historical documents

Consensus forecasts require a documented pre-release snapshot. Philadelphia Fed SPF is a separate quarterly expectations source, not a replacement for each CPI/payroll consensus. Missing expectations stay null. FOMC minutes, transcripts and staff forecasts can become public well after the meeting; archive access today is not contemporaneous availability.

## Acceptance

Pilot includes initial/revised releases, a daylight-saving boundary and a delayed-publication document. Validate unit/annualization distinctions and recompute changes independently. Deliver vintage coverage, release links, as-of joins, missing fields and failures. No silent forward/back filling across releases. Financial surprise labels require valid expectations and vintage inputs.

## Forecasts and expectations, expanded source plan

Qualify Cleveland Fed inflation nowcasts and Atlanta Fed GDPNow as named model-forecast baselines. Do not label them market consensus. For GDPNow the official workbook distinguishes a pre-live deep archive (2011Q3–2014Q1) from the archive beginning in 2014Q2. A hindcast calculated later is not a public historical signal. Use update publication times, not simply the time of the economic input release; updates can arrive hours afterward.

Philadelphia Fed Tealbook/Greenbook datasets are useful research material but the projections become public after a roughly five-year lag. They cannot be placed in a historical retail decision packet at the original FOMC meeting date. Keep retrospective educational use separate from tradable evidence. Public FOMC projections, statements, minutes and delayed staff materials are different document types.

A community FRED/calendar collection (S102) provides partial consensus fields and admits approximate dates for many older records. Inspect original generation and joins before any reuse. Do not equate latest FRED observations with initial releases; do not assign every old event a modern standard release hour. Match the exact measure: nominal versus real GDP, year-over-year versus monthly inflation, and commodity PPI versus final-demand PPI. A text label such as replay-ready is not a verification result.

## Free expectation archive pilot

Calculated Risk offers a concrete candidate to test before paid consensus feeds. A January 8, 2015 evening archive post reports 240,000 expected payrolls for the next morning; BLS's January 9 release reports 252,000. Inspect exact original post/version, underlying poll/provider if named, units and release linkage. Do not silently call every reported expectation Bloomberg/Reuters consensus or treat a model nowcast as a survey.

For a bounded pilot select several pre-release posts across eras and event types, including a missing expectation and a changed forecast. Extract indicator/reference period, expected value, mean/median/range if stated, survey/source, posted timestamp/precision, capture/version and actual first-release document ID. Keep source-specific consensus values when providers disagree. Today's retrodated page has lower availability confidence than a preserved contemporaneous capture. If only a post-release article cites an expectation, mark that provenance explicitly rather than relabeling it an independently archived pre-release poll.

## Survey expectations and release consensus have separate contracts

The official [SPF CPI definition](https://www.philadelphiafed.org/surveys-and-data/cpi-spf) is quarterly-average-index growth at an annualized seasonally adjusted rate. Do not subtract that figure from a monthly CPI print and call the difference a release surprise. Store target variable, transformation, reference period, forecast horizon, survey close/publication time and realization vintage. Forecaster cross-sectional dispersion measures disagreement; it is not automatically a predictive interval for inflation. Use a survey's probability/density fields only under their own documented bins.

S127 Finance Calendar is a paid gap candidate, not a free historical consensus solution. Current provider docs separate schedule-only free access from paid figures/history and distinguish official observations from retained release records. No account or API request was made. Only revisit after the Calculated Risk/public pre-release pilot, and require original poll provenance and timestamp/version evidence rather than accepting a marketing coverage number.

For S128 create a metadata-only index first, separating Data Watch release commentary from pre-release outlooks. A bounded pilot should pair one preview and subsequent report with the original government release. Extract expectations provider/statistic if stated; otherwise mark unknown, not Bloomberg/Reuters by inference. Keep report-level publication/capture evidence and chart attribution. S129 supplies a model-news baseline: a release minus the model's expectation is not a market-survey surprise. Example code omits some production inputs; do not claim to reproduce the published nowcast from the repository alone.

## BEA and older Commerce releases: qualified collection route

Start with the [BEA release archive](https://www.bea.gov/news/archive), apply product/year filters, and save a metadata-only manifest before fetching selected documents. The archive explicitly warns that its values may have been superseded. Qualify HTML/PDF duplicates by release identity and content rather than counting both as events. The [April 2000 release](https://www.bea.gov/news/2000/personal-income-april-2000) was readable and contains its stated transmission time and prior-versus-revised observations. A stated release time is evidence about the scheduled publication, not proof of when today's archive copy first appeared. Preserve original units, seasonal adjustment, nominal/real status and reference-year basis. Do not conflate PCE spending growth with PCE price inflation.

For older material, use [FRASER Commerce news title 6148](https://fraser.stlouisfed.org/title/united-states-department-commerce-news-6148). Its [JSON metadata](https://fraser.stlouisfed.org/metadata.php?id=6148&json=1&type=title) was readable; an individual 1947 release citation was visible. This establishes a long-history route, not complete monthly coverage. The metadata advertises a title API, but that endpoint was inaccessible through this research tool; the rendered API documentation did not expose operational instructions. Do not invent an API schema or launch unbounded enumeration. Inspect current documentation and test a bounded metadata request before selecting the worker transport. Record missing years/issues explicitly.

Pilot proposal: six releases across eras, including an original/revised pair and an older scanned item. Save stable title/item IDs, release number, observation period, stated publication date/time with precision, original/capture/version evidence, document hash, page/table/cell coordinates and OCR confidence. Reject uncertain signs, decimal points, parentheses and table-column alignment for human adjudication. Preserve historical GNP/GDP terminology rather than silently renaming series. Separate original issue date from modern digitization date. Acceptance includes independent cell checks and a coverage report; no automatic large OCR run.

[BEA's GDP conventions](https://www.bea.gov/news/gdp-release-additional-information) distinguish advance, second and third estimates, annualized quarterly growth, and later annual/benchmark updates. Third estimates remain revisable. Chained-dollar components generally do not sum to the headline aggregate. Use vintage-specific conventions, not a current definition page as proof of every historical regime. Add paired evals for annualized versus quarter-on-quarter growth and preliminary versus later estimates before training examples are generated.

## Econoday public partner archive: concrete older expectation pilot

S140 adds a named-survey route. The [2010 Fidelity-hosted report](https://fidelity.econoday.com/byshoweventarticle?cust=fidelityFIPlus&fid=445897&lid=0&year=2010) identifies Econoday Consensus Survey and previews the following week's CPI. Its heading and byline have differing dates, both earlier than the release; exact original-publication clock and preserved pre-release version remain unestablished. Follow source-linked archive navigation; the 2010 index endpoint was inaccessible through the research tool. Do not brute-force fid IDs or silently merge partner mirrors.

Proposed pilot: six prespecified previews across event types/eras, including [2005 payrolls](https://fidelity-advisor.econoday.com/byshoweventarticle?fid=757&lid=0&year=2005), one missing survey statistic and one ambiguous source date. Save original URL, article/partner IDs, byline/heading dates separately, preview window, survey attribution, units, target month, point forecast, reported range and timing confidence. Mean/median and sample size stay unknown unless stated. For signed ranges, preserve printed order and numeric endpoints before normalization. Join each to its original government release; preserve all survey versions if found rather than choosing the one nearest the eventual actual.

The visible R006 development case now pairs the 2010 preview with BLS and distinguishes arithmetic from availability evidence. It is excluded from training, including derivative questions on the same source event. The preparation pilot must use different events/templates. An archive page readable today is not proof of unchanged original content; use captured/version evidence where available and retain qualified educational use when replay eligibility remains unknown.

S141 is a lower-priority field/schema lead only. Its claimed structured CSV does not establish survey provenance or point-in-time actuals. No scrape or historical CSV has run here. Paid Econoday enterprise archives and other vendor APIs remain later gap candidates; do not move to them before the free public-preview pilot is measured.

## Public expectations and event-study boundaries

S144's [official schedule](https://www.newyorkfed.org/markets/market-intelligence/survey-of-market-expectations) distinguishes survey distribution/questions from public aggregate results. Current results are published approximately three weeks after the meeting, following minutes. Keep distribution, response, meeting and public-result dates separately; verify historical exceptions. An older pre-meeting response cannot become a public feature at that same meeting merely because it is a forecast. Keep survey redesign/merged populations distinct when building time series.

S145 [USMPD](https://www.frbsf.org/research-and-insights/data-and-indicators/us-monetary-policy-event-study-database/) is a compact public derived artifact with event timestamps and separate statement, conference, combined-event and minutes windows. Qualify a few rows and definitions before acquisition at scale. A 70-minute conference-window return is available after that window, not at its start. Do not include a full-window reaction in a pre-event decision or shorter-window outcome prediction. Inspect any PCA/normalization fitting window and preserve derived-shock revision; raw commercial tick data is not supplied by the existence of these public summaries.

S146 is a model-derived decomposition with an ambiguous class, not direct observed supply/demand truth. Preserve the published method version, input vintage, classification uncertainty and availability; use retrospective conceptual tasks if contemporaneous observations cannot be established. Do not fill missing CPI consensus with this PCE decomposition.

## FRED-MD/QD vintage and correction pilot

S071's [official page](https://www.stlouisfed.org/research/economists/mccracken/fred-databases) gives separate vintage bundles and current-month files. Inventory metadata first; do not fetch the ZIP bundles in this research phase. Preserve header/transform metadata separately from dated rows, and qualify per-series release lags and transformations before estimating factors. Fit any imputation, standardization, PCA and predictive coefficients within permitted training windows.

The [official change log](https://www.stlouisfed.org/-/media/project/frbstl/stlouisfed/research/fred-md/fredmdchanges0324.pdf) records wrong seasonal-adjustment inputs, changed claims aggregation, volatility-series replacement and retrospective changes to older vintage files, including removal of a series from all vintages in 2024. Thus a vintage-named file retrieved today is not guaranteed to equal the originally distributed bytes. Store retrieval time/hash and known correction provenance. Keep corrected-research and originally-available representations separate where reconstructible; unknown original bytes remain unknown. These findings qualify the shortcut of using current.csv as a historical macro panel.

## Targeted archive follow-up after review

FRASER title 144 (S251) provides a concrete older Employment Situation route: [title](https://fraser.stlouisfed.org/title/employment-situation-144), [JSON metadata](https://fraser.stlouisfed.org/metadata.php?id=144&json=1&type=title), and a [January 1966 PDF](https://fraser.stlouisfed.org/files/docs/releases/bls/bls_employnews_196601.pdf). The sampled ten-page release prints February 8, 1966, without an exact clock. Its reference month is not its publication date. OCR has damaged numeric punctuation, so compare any accepted numbers with the page image and row/column headers; never automatically replace every OCR zero/letter with a decimal.

Title date coverage is not proof of every monthly issue or first-version integrity. The title metadata notes a missing October 2025 publication and has an end-date field that can lag the current title page. Enumerate observed item IDs and release dates with a gap report; do not generate a complete-looking calendar from month names. Do not assume modern Friday/08:30 release conventions apply to older periods. Unknown clocks preclude intraday replay unless separately established; daily conservative availability needs its own documented evidence/delay rule.

ALFRED's [help](https://alfred.stlouisfed.org/help) describes updates typically within one business day and a hierarchy of source/provider/FRED-first-available release dates. Its [download guide](https://alfred.stlouisfed.org/help/downloaddata) says revision-vintage lists omit unchanged releases. Therefore use the official release schedule/event inventory for the opportunity denominator; a list of revised vintages is not a complete event calendar or proof of 08:30 feed availability. Reconcile PAYEMS levels/changes within the same vintage rather than subtracting two independently selected first-release observations.


The existing R006/S1402010 consensus URL had no returned CDX capture in one exact Aug1–13 query; this does not establish absence across old domains or alternative URLs. Retain the current example for explicitly retrospective arithmetic/source reasoning, not clean pre-release consensus proof. Missing consensus need not block an extraction pilot: keep the field unknown and avoid calling actual-minus-prior a consensus surprise. Source-specific nowcasts are separately named forecasts, not replacements silently relabeled as survey consensus.


Use the [official household/payroll comparison](https://www.bls.gov/web/empsit/ces_cps_trends.htm) when normalizing employment concepts. Persons, jobs, reference periods and coverage differ. Do not force the two reported changes to match or infer that rising employment forbids a higher unemployment rate. Population controls and benchmarks can also change comparability. Preserve original survey/definition/vintage IDs and distinguish an arithmetic identity from a statistically significant or causal labor-market conclusion. Current methodology documentation is a concept reference, not proof that every historical definition was identical.

## FOMC disclosure and clock regime qualification

Use the [1994 statement](https://www.federalreserve.gov/fomc/19940204default.htm), [January2000 disclosure-policy announcement](https://www.federalreserve.gov/boarddocs/press/general/2000/20000119/default.htm), [March2013 timing change](https://www.federalreserve.gov/newsevents/pressreleases/monetary20130313a.htm) and actual event inventory. They do not support copying modern statement fields/times into every older meeting. The1994 statement has no explicit numerical target or clock in the inspected text; its displayed last-update date does not prove original byte identity. The [1994 calendar](https://www.federalreserve.gov/monetarypolicy/fomchistorical1994.htm) explicitly dates the February3–4 meeting's minutes release March25. Keep event date, document date, public release, exact/assumed clock and version proof separate.

Scheduled statements and later conferences/SEP/minutes are different information packets. A scheduled clock does not prove actual arrival at precisely that time. Historical all-meeting coverage and exceptional announcements require an issue inventory, not a generated calendar. Do not replace unknown old-policy numerics by recollection from today's target history inside an allegedly source-only extraction task.

## USMPD source-code qualification before numerical reuse

The code findings now inspect the public S145 R bundle at an exact SHA256. This is a useful derived event-measure reference, not a raw quote archive or a ready forecasting feature table. Follow the pinned code review for full-sample fitting, daily normalization and date-only joins. For future worker execution, inspect a tiny event/field slice, preserve original event/window times and parameter-fit dates, and state whether the task is retrospective measurement or a reconstructible contemporaneous forecast. Do not run a full latest-sample PCA once and inject its historical factors into earlier decisions. No numerical file inspection or run occurred here.


## Actual same-day BLS version leads

The official archive index identifies `empsit.nr0.htm` as the rolling current-publication URL. Two bounded exact release-window queries/replays now validate October6 and November3,2023 captures with matching CDX payload digests and Memento GMT times. Date-specific archive paths alone returned no same-day records. Worker10 records exact versions/hashes and a finite two-event development handoff. No price outcomes, forecasts, training labels or full monthly archive were acquired.

## Optional longer-horizon forecast reference: Livingston (S256)

The official [landing page](https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/livingston-survey) links documentation, release-date and historical data files plus errata. Median/release-date workbook HEAD checks succeeded; no workbook body was downloaded. Use saved routes in livingston_survey_2026-12-06.json, rediscover current links and pin the actual downloaded bytes in any later assigned job. This is an optional longer-horizon reference, not another active pilot or a substitute for pre-payroll consensus.

Preserve survey date, public release date/clock, questionnaire base, target endpoint, respondent/aggregate type, index identity/base and file correction version. Current SPIF begins December1990; do not splice the separately discontinued1952-June1990 series into it without reconciling changing index definitions and scale. Period-end price-index forecasts are not SPY total-return forecasts. Quarantine sentinel/blank values using the exact file documentation. Inspect only the required variable/horizons and a few chosen original release comparisons before any full-history transformation.

Keep mean, median, individual forecasts, growth-of-summary and dispersion distinct. The newsletter changed from mean to median in June2000; errata document later changes to individuals and aggregates. Resolve original-publication versus corrected-current versions before dated replay. A month/year survey label does not imply public availability on its first day.

Research interpretation: forecaster disagreement is not a calibrated distribution of the future outcome, a true probability label, or an options-implied distribution. Use it as a separately named benchmark/feature only after timing qualification. Do not turn each respondent into an independent market outcome, carry a survey into earlier dates, fabricate missing forecasts, infer trading edge or generate buy/sell gold from consensus. Report the much smaller number of release occasions and horizon overlap.

## Rate definitions for equity/options context (S010/S257)

Treasury's inspected FAQ defines CMT rates as par/bond-equivalent yields, not zero-coupon rates. Converting a quoted yield to an effective annual yield does not bootstrap a term structure. For any discount input preserve source/maturity, percent-versus-decimal units, compounding, day count, observation/publication clock, interpolation and the explicitly assumed conversion. A flat-rate approximation must be labeled as an approximation.

The Fed staff nominal curve is an optional long-history source, not an active bond-trading branch. Its HTML header distinguishes SVENY zero yields, SVENPY par yields and different forward conventions. The published yield grid is1–30years; no days/months extrapolation is qualified here. Daily estimates are generally posted weekly and may be revised, so do not use a Friday observation as if its fitted public artifact was released Friday. Keep reconstructed estimates separate from then-public inputs.

The CSV HEAD returned403; do not retry through alternate identities or infer absence from that response. Official method/Q&A and HTML metadata were readable. No numeric history was downloaded. Later assigned qualification should inspect a few named columns/rows, units, missing markers, model/vintage and publication timing before a broader fetch. Do not apply a stock-return outlier rule to model coefficients: flag unusual parameters and inspect the resulting curve rather than silently deleting an observation. Exact routes/depth are in rate_curve_definitions_2026-12-07.json.
