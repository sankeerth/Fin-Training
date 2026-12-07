# News archives and social source access

## Findings and recommendation

Investigate Yahoo Finance as a familiar discovery and market-data candidate, but select training corpora based on original provenance, historical completeness and usable rights. A reading subscription, working scraper or open-source client does not establish archive completeness or training permission. Separate four uses: domain text for continued pretraining, reviewed demonstrations for SFT, contemporaneous retrieval, and historical event evaluation. Each has different access and timing requirements.

These are documentation and source-access findings from the research pass. See the source index for inspection depth. No bulk archive extraction has been validated.

## Yahoo Finance

[Yahoo historical-data help](https://help.yahoo.com/kb/finance-app-for-ios/download-historical-data-yahoo-finance-sln2311.html) was available as an official search result describing historical prices, dividends and splits, with subscription and instrument-dependent CSV access. Direct page retrieval failed in this research tool. Recheck the current subscription and instrument behavior before buying anything. This help page does not document a decades-long full-text article archive.

[yfinance](https://github.com/ranaroussi/yfinance) README was inspected. It describes unofficial access, market data and news search; it explicitly notes lack of Yahoo affiliation and personal-use limitations for the underlying API. The code license does not license the data. It is a prototype candidate, not proof of comprehensive historic news or options-chain archives. Exact history adjustment behavior and endpoints require code review before any test.

Direct public retrieval of finance.yahoo.com and Yahoo terms failed through this tool. No authenticated request, scrape or download was tested. Yahoo article archive access, completeness and model-training permission remain unresolved. Do not substitute search-engine snippets for a corpus.

### Proposed article archive feasibility sequence

1. Define whether Yahoo-original articles, syndicated articles, or both are needed. Track original publisher and Yahoo display URL separately.
2. Verify current official or authorized archive/bulk/API offerings and applicable terms. Do not assume the retail subscription includes bulk export.
3. Ask whether Yahoo-origin material is available through an authorized distributor. For syndicated Reuters/AP/other stories, evaluate the original publisher or an authorized archive rather than collecting duplicate Yahoo copies. These routes require confirmation, not assumption.
4. If a permitted route exists, request a small coverage sample across selected years, tickers and event days. Compare returned IDs/counts with available catalog counts, inspect pagination and missing-body behavior, and measure original timestamps and update history.
5. Produce a backfill specification partitioned by time and provider. Record checkpoints, counts, retry behavior, raw record IDs, hashes and missing intervals. Do not label historical coverage complete unless a reference inventory supports it.
6. Stop at a documented unresolved access dependency if no suitable route is established. Prefer an accessible licensed alternative over treating an unofficial endpoint as a complete archive.

### Proposed price data pilot later

Verify access and rights, then compare a small set containing a split, dividends, ticker change and delisting against an independent provider. Specify raw vs adjusted OHLCV, adjustment factors, exchange session/timezone and unsupported instruments. This is a pilot specification; no price requests were executed.

## Major publisher archive candidates

| Candidate | Current evidence | Proposed disposition |
|---|---|---|
| Reuters through LSEG | [Developer documentation](https://developers.lseg.com/en/product/news/news_service_rdp) describes headlines/body/metadata, Reuters archives back to 1996 and a shorter API window | Prioritize qualification for historical news; confirm separate archive delivery, exact coverage, costs and training rights |
| Dow Jones Factiva and Newswires | Product page inaccessible; official client README documents archive query/extraction | High-priority investigation; do not assume WSJ/Barron's/MarketWatch coverage or AI training rights from a retail subscription |
| Bloomberg | Official Event-Driven Feeds page reviewed: machine-readable news and metadata; exact archive unverified | Investigate enterprise historical news and allowed uses separately from retail reading access |
| Financial Times | Legacy Content API notes reviewed; current enterprise page inaccessible | Investigate archive and licensing, especially macro commentary |
| CNBC and Yahoo Finance | Yahoo market-data docs partially inspected; article archive route unresolved | Investigate publisher-original news and transcripts, with syndication deduplication |
| Seeking Alpha | Official transcript offering reviewed; target publication delay after call completion matters | Investigate earnings transcripts and commentary separately; distinguish company speech, author opinion and publication timestamps |

LSEG documentation separates a recent API window from older archives. Do not infer that a regular endpoint can backfill decades. Conflicting coverage claims across product pages must be resolved for the exact contracted dataset.

## X

[Official full-archive search documentation](https://docs.x.com/x-api/posts/search/quickstart/full-archive-search) describes date-bounded queries, pagination and public-post history back to March 2006, subject to access. This is not a promise that every historical post is retrievable or that a consumer X subscription includes developer access. Pricing, storage/deletion obligations and current training restrictions need a dedicated terms review before collection. [Developer policy](https://docs.x.com/developer-terms/policy) was opened; that alone does not establish training permission.

Prioritize official Federal Reserve, BLS, BEA, SEC, exchange, issuer and established news-provider accounts, verified through their official websites. Add individual experts only after reviewing expertise, sourcing, corrections and conflicts. Avoid selecting commentators retrospectively because they became famous after successful predictions. Use stable IDs, quote/repost linkage and original release links; engagement counts observed today are future information in historical replay.

## YouTube and educational sources

[YouTube captions.download](https://developers.google.com/youtube/data/reference/rest/v3/captions/download) requires permission to edit the video's captions. A public video or metadata listing does not establish that the official API will download its transcript. Prefer publisher-hosted transcripts, authorized files or creator permission. Metadata discovery and transcript acquisition are separate steps.

- [Cboe Options Institute](https://www.cboe.com/optionsinstitute/learningportal): official page reviewed; offers courses and a webinar replay archive. Prioritize for options curriculum references; verify training rights and exact archive coverage separately.
- [Federal Reserve](https://www.federalreserve.gov/website-linking-policies.htm): official policy identifies its social presence and its website as the primary source. Prioritize original statements and press-conference transcripts; use official videos for supplementary content.
- [OIC](https://www.optionseducation.org/): candidate for options mechanics; archive and permissions still need inspection.
- [Aswath Damodaran](https://pages.stern.nyu.edu/~adamodar/) and [his author blog](https://aswathdamodaran.blogspot.com/): candidate for valuation and financial reasoning rather than a swing-trading signal source. University landing page returned no substantive text here; course archive and content rights need review.
- Reuters, Bloomberg, CNBC and Yahoo Finance official channels: candidates for interviews and event context; confirm identity, content rights, transcript availability and editorial vs promotional segments before selection.

## How to turn articles into training value

Preserve the original text and revisions where permitted; strip navigation without changing numbers, negation, quotes or attribution. Link syndicated copies to a canonical story while retaining availability differences. Group related events across train/eval splits. Extract entities, event type, reported numbers, previous values, consensus when independently available, and uncertainty. Human-audit a small sample of derived demonstrations. Keep future outcomes in a separate table and never insert hindsight into the model's contemporaneous rationale.

For educational video, retain transcript-to-video timestamps, speaker and publication date, check numeric transcription and chart references, and reject examples that cannot be understood without unseen visuals. Evaluate whether these examples improve held-out tasks before scaling.

## Research update

Read [free archive access](free_archive_access_plan.md), [free-first policy](free_first_source_policy.md) and [individual source roster](individual_sources.csv) for the newer findings. The Kobeissi Letter's working official domain is [thekobeissiletter.com](https://www.thekobeissiletter.com/), and its [feed page](https://www.thekobeissiletter.com/about/feed) verifies @KobeissiLetter. The homepage identifies a free Chart of the Week alongside premium content. No comprehensive historical article/tweet export has been established.

The dedicated X agreement review is now complete enough to change the default corpus decision: its inspected restrictions exclude foundation/frontier-model fine-tuning/training via API/content absent applicable authorization. The earlier archive access discussion is not a recommendation to train on tweets. Use independently qualified author publications and original evidence sources.

## Further publisher checks

The [official Dow Jones Python client](https://github.com/dowjones/factiva-analytics-python) documents archive query volume checks and snapshot extraction with authenticated entitlements. This is a concrete delivery mechanism, not a free archive. Qualify publisher coverage and uses only if a free-source gap justifies it.

[Bloomberg Event-Driven Feeds](https://professional.bloomberg.com/products/data/enterprise-catalog/event-driven-feeds/) documents structured textual news and metadata, but the inspected page does not establish specific historical coverage or our training rights. Legacy [FT Content API notes](https://ft1144enterpriserefresh-live-6f40ccdb87-204609e.aldryn-media.io/filer_public/68/a2/68a21d00-3607-4cdf-8a94-3c78b10d3052/ft_content_api_user_notes.pdf) distinguish first publication, major updates and body content; current service/terms require verification.

[Seeking Alpha's offering page](https://about.seekingalpha.com/transcripts) describes quarterly call coverage and a target transcript turnaround of about six hours after completion. A call's start time is therefore not a valid default transcript-availability time. Historical export and training permission remain unresolved. Prefer issuer-hosted releases/transcripts where qualified; public scraped transcript collections need independent provenance checks.

## Free-first following and lesson priorities

For relevant learning material, start with OIC/Cboe written references, selected tastylive slides, Moontower and Grimes lessons, Carver's system-design writing and narrowly scoped Chan methodology. For macro, prioritize original government releases plus Calculated Risk and First Trust previews/interpretations where qualified. These are proposed reading/indexing priorities, not subscriptions placed or proof of prediction skill. Euan Sinclair is an additional relevant author lead pending actual archive qualification. Paid books/newsletters are optional later gap fillers.

S138 provides public options lesson/slide candidates; S139 describes account-dependent replay/log export. A broker's downloadable trade log is not a public raw options-chain warehouse, and educational-site registration is distinct from opening a brokerage account. Keep both outside current execution.
# Additional free text routes qualified on December 5

The [CNBC press room](https://pressroom.versantmedia.com/cnbc/press-releases) provides selected readable interview transcripts, including a [Dimon interview](https://pressroom.versantmedia.com/cnbc/press-releases/cnbc-exclusive-transcript-jpmorgan-chase-chairman-ceo-jamie-dimon-speaks-1). Preserve transcript/excerpt labels and speaker attribution; verify economic claims separately. The main CNBC route was blocked to this research tool, while press-room pages were readable. This establishes a concrete partial source, not a complete historical export.

Institution-hosted publisher interviews provide another route. The [St Louis Fed PDF](https://www.stlouisfed.org/-/media/project/frbstl/stlouisfed/musalem/2025/musalem_financialtimes_06-june-2025_final.pdf) explicitly identifies edited FT-provided excerpts. A reputable speaker's informal discussion is not a universal mathematical definition or calibrated forecast. Use conditional policy reasoning and attribution, checking numbers and distribution concepts independently. Interview date alone does not prove first-publication availability.

S153's annotated earnings-call text can precede audio work. S157 is a correction/context lead with separate source conditions. S154/S155 add optional broadcast-caption routes; GDELT's [business-channel note](https://blog.gdeltproject.org/compiling-a-list-of-all-non-news-broadcasts-in-the-tv-news-archive-from-business-channels-over-the-past-decade/) also warns that human keyword filters can classify useful business shows as non-news. Do not infer absence from a news-only filter. See the archive and video-worker instructions for the bounded qualification path.


## Further credible free written/long-history routes

S237/S238 add or deepen official Oaktree/Berkshire written archives. Oaktree supplies dated public memos and an advertised compilation whose direct HEAD check failed; Berkshire supplies selected original HTML/PDF letters, with report year distinct from publication. These can teach financial reporting, uncertainty and source criticism without processing video or buying a book. Their long-term/credit emphasis remains secondary to the US swing/options goal; famous successful commentary is not a forecast ledger.

S234–S236/S239 extend historical company discovery: public issuer-report PDFs, distinct NARA metadata systems, a small university-digitized report collection and a library guide distinguishing free indexes from licensed bodies. Exact routes, scope and small check results are in [historical source evidence](../07_research/access_probes/historical_company_sources_2026-12-06.json). They do not establish a complete market history or original public-release clock for every old document.
