# Free historical news and Yahoo Finance access plan

## Recommendation

Start with existing research corpora and targeted archive indexes, then fill specific gaps from original publishers and official releases. Do not buy a news subscription merely to discover whether it includes bulk archives. No complete, rights-cleared, free Yahoo article archive has been established. There are useful free partial routes.

## Routes found

| Route | Evidence and limitations | Decision |
|---|---|---|
| FelixDrinkall financial-news-dataset | Author describes 51,272 Yahoo articles from 2017–2023, with publication/modification/crawl fields and future price labels; [repository](https://github.com/FelixDrinkall/financial-news-dataset) | Prioritize a small provenance/rights/timestamp audit; remove future prices from model inputs |
| edaschau financial_news | Public [dataset viewer](https://huggingface.co/datasets/edaschau/financial_news) shows about 6.15M rows and Yahoo URLs, including 2004-dated examples; a malformed date and nonfinancial content are visible | Optional high-volume candidate; do not infer full 2004–present coverage or accept uploader license as publisher permission |
| FNSPID | Large author-published price/news collection; [repository](https://github.com/Zdong104/FNSPID_Financial_News_Dataset) | Optional pending rights conflict, timestamp and missing-body audit; not Yahoo-complete |
| Common Crawl main corpus | [Official access guide](https://commoncrawl.org/get-started) and [URL index](https://commoncrawl.org/url-index) support targeted archived-page discovery | Prioritize feasibility: URL inventory first, selected WARC records second; incomplete snapshots and third-party rights remain |
| CC-NEWS | [Official announcement](https://commoncrawl.org/blog/news-dataset-available) documents daily WARC releases from 2016 | Optional complementary crawl; do not assume the CC-MAIN index also indexes CC-NEWS |
| GDELT | [Official data page](https://gdeltproject.org/data.html) provides bulk event/graph data | Prioritize metadata/event discovery; URLs and features are not a licensed full-text corpus |
| Webhose/Webz.io free financial datasets | [Repository](https://github.com/Webhose/financial-news-dataset) describes weekly samples and sentiment-based sampling | Optional pipeline pilot, not representative complete news; inspect linked terms |
| Public publisher archives, author feeds and issuer releases | Site-dependent | Use permitted native archives; retain original source and availability |
| Library/institutional access | Catalog-dependent | Investigate only if user already has access; reading privileges do not imply mass export/training rights |

## Common Crawl collection design for a smaller worker

First query available CC-MAIN collections and domain/URL indexes for finance.yahoo.com/news/ and historical URL variants. Partition by collection and URL prefix, paginate and record returned capture metadata. The main crawl's CDXJ and columnar indexes are different access choices; prefer bounded CDXJ work first to avoid paid query services or giant scans. The columnar index can be queried locally with suitable tools; data access being free does not make compute/storage free.

For qualified content, request only selected WARC records using archive filename, byte offset and length where provided. Parse WARC/HTTP, preserve canonical URL and raw capture metadata, and extract article body separately from page title/summary. Distinguish crawl time, claimed publication time, modification time and first known availability. Capturing an old article today does not prove that exact text existed on its claimed publication date.

Deduplicate capture versions and syndicated copies while retaining meaningful corrections. Group by story/event before splitting. Quarantine malformed dates, consent pages, paywall stubs, advertisements, nonfinancial pages, missing body and uncertain provenance. Measure accepted counts by publication year, crawl year, publisher and ticker. Never substitute successful download counts for completeness.

CC-NEWS requires its own inventory/processing route; do not promise cheap random Yahoo-only extraction from a corpus without a suitable index. Study existing extraction tooling first. Internet Archive/Wayback is a secondary discovery candidate, not an assumed complete or unrestricted bulk export service.

## No-cost pilot specification

Metadata-only discovery first. Then, if permitted and available, cap a pilot at 25–50 article records across at least three eras and several events. Include at least one corrected story, duplicate syndicated story and failed page. Compare article timestamps with cited original releases. Deliver access results, provenance, sample checks and coverage gaps. This is a proposed pilot; no corpus or article-body download was performed in this pass.

Do not use blind proxy rotation or access-control bypass code found in repositories. A blocked source is an access finding, not a reason to quietly change identities or claim a successful archive.

## Training uses

Use qualified articles to teach event extraction, evidence comparison, attribution and conditional implications. Keep market outcomes separate from teacher prompts. Use contemporaneous retrieval for changing facts. Reserve any raw-text continued-pretraining corpus for a controlled comparison after the first SFT baseline. A huge archive is not automatically more useful than a smaller well-timed corpus.

## Additional checks from this pass

The FelixDrinkall [LICENSE](https://github.com/FelixDrinkall/financial-news-dataset/blob/main/LICENSE) is CC BY-NC-SA 4.0; its [HF mirror file listing](https://huggingface.co/datasets/luckycat37/financial-news-dataset/tree/main) lists yearly compressed files for 2017–2023. This establishes a concrete public distribution route, not unrestricted trading-model use.

[CCFinance](https://huggingface.co/datasets/marcusinthesky/CCFinance) provides provenance/date/issuer metadata and linked text; its usable flag can include captures after publication day. Apply our own availability boundary. Inspect upstream Fine-News/INFINI-NEWS before rebuilding a large raw extraction pipeline.

A single exact-URL Common Crawl index query was attempted through the research tool and was inaccessible. Two HF API metadata routes also failed, while ordinary dataset/tree pages were readable. These failures do not prove the services lack data. No WARC, compressed article file or corpus shard was downloaded.

## Follow-up: what a decades-long archive claim would require

Common Crawl states that its crawl repository has collected web data [since 2008](https://www.commoncrawl.org/about). This is capture history, not the publication-date range of every captured article. Later captures may preserve older articles but do not establish their original wording or availability. Before 2008, investigate native archives, legacy Yahoo URL namespaces and Wayback separately; do not imply that the CC-MAIN crawl calendar alone reaches the 1990s.

A newly inspected [multi-source news collection](https://huggingface.co/datasets/Brianferrell787/financial-news-multisource) claims 1990–2025 coverage across 24 subsets. That combined range is not Yahoo-only full text. Its access conditions specify noncommercial research/education and original-source obligations. It includes known Yahoo corpora, so it may add duplicates rather than new coverage. Use its component list as a discovery map pending per-subset qualification. Do not import wholesale or use its day-level trading anchors as proof of original availability.

A follow-up metadata probe could read Common Crawl's collection listing successfully. Queries for a Yahoo prefix/page count and exact Yahoo host, a Wayback CDX sample for 2000–2001, the Wayback availability endpoint, and Yahoo's sitemap were inaccessible through the research tool. These were small metadata probes; no article body or shard was acquired. The results establish an access limitation of this research route, not absence of those archives.

The deliverable we can establish is a versioned, bounded historical collection with an honest coverage table. Track year, URL namespace, original publisher, body versus headline, unique story count, capture/version dates, missing intervals, availability confidence and usable rights. Completeness requires a publisher/reference inventory to compare against; without one report measured coverage and unknown gaps. Do not delay all training or eval work until a perfect Yahoo archive is found: use qualified official data and representative documents in parallel.

## Newly qualified discovery tooling and misleading names

The independent [ccrawl news-index documentation](https://tamnd.github.io/ccrawl-cli/reference/news-index/) describes a community-built Parquet index, `open-index/ccrawl-news`, and a search fallback that can scan source WARCs when an index is unavailable. This could reduce targeted discovery work, but its HF card/stats endpoints were inaccessible through this research tool. Coverage and correctness remain unverified; do not start a potentially large automatic scan. Its documented partial-month behavior requires checking published-versus-expected shards before interpreting zero matches. Review the implementation and pin a revision before adoption.

For Yahoo, match exact hosts such as finance.yahoo.com and historical URL paths. A registered-domain field normally groups under yahoo.com, so filtering that field for finance.yahoo.com can falsely return no results. Preserve original URL and host and measure each separately. A query nearest a historical date may select a later capture: require capture time at or before the replay decision, not merely the closest capture.

The HF namespace [Yahoo-Finance-News/FineWeb2025](https://huggingface.co/datasets/Yahoo-Finance-News/FineWeb2025) is a false positive for the requested archive. Its card explicitly describes a FineWeb-Edu derivative, says it is not news-only, and uses capture year rather than article publication year. The viewer shows unrelated general web content. Exclude it from the Yahoo article route; publisher-looking account names do not establish publisher identity or corpus scope.

## Browser metadata feasibility result, December 5

The actual Common Crawl index UI loaded and displayed collections from 2008–2009 through November 2026. A Yahoo news-prefix query in the Summer 2013 collection remained loading. A subsequent direct request to that selected collection using the documented JSON output and limit=5 produced a visible HTTP 504 Gateway Time-out. The temporary browser tab was closed. No capture rows, WARC records or article bodies were obtained. This is a narrower, concrete endpoint failure than the earlier research-tool access errors; it does not establish absent Yahoo coverage.

A later worker should use the bounded request/time budget in the spec, provider-friendly retry/backoff and a qualified existing index/corpus alternative. Do not repeatedly hammer this endpoint or treat an unbounded browser search as the low-cost discovery implementation. The [documented CDX API](https://github.com/webrecorder/pywb/wiki/CDX-Server-API) supports explicit limits and pagination; a limit constrains returned records, not necessarily server work or response latency.

## Further concrete routes: Defeat Beta and Reuters research windows

S137 [Defeat Beta](https://huggingface.co/datasets/defeatbeta/yahoo-finance-data) is now a priority bounded pilot alongside S044. Its current US folder publishes separate news and transcript Parquet files. The card gives schemas and queries; historical breadth and exact article availability remain unmeasured. Pin a full dataset revision before querying. The inspected [spec.json](https://huggingface.co/datasets/defeatbeta/yahoo-finance-data/blob/main/spec.json) provides file-update times, hashes and footer metadata; its news and transcript sizes are approximately 1.61 GB and 2.31 GB. Those timestamps describe dataset updates, not first publication. No Parquet bytes were queried.

Proposed route: read the pinned spec/footer within a byte budget, project metadata columns first, then qualify a few individual bodies. Do not issue a global min/max or full-body scan merely because SQL looks short. A LIMIT does not bound network bytes; inspect row groups and record actual traffic. The [client cache documentation](https://raw.githubusercontent.com/defeat-beta/defeatbeta-api/main/doc/api/Local_File_Cache.md) describes range reads and identity-bound extents; performance claims remain untested. Preserve UUID/publisher/link and deduplicate the same story across tickers.

S135 [NIST Reuters collections](https://trec.nist.gov/data/reuters/reuters.html) offer an institutional research-request route for specific older windows. RCV1 and TRC2 can add original news, but do not fill all intervening years. Eligibility and purpose need confirmation under the posted forms; no request or message was sent. S136 is an unofficial Reuters headline/URL index, not full text. Its provided reader uses pickle deserialization; do not execute it casually on external files. Treat both as scoped alternatives, without relabeling them Yahoo archives.

## Broadcast and publisher-interview alternatives

S035's official press-room text and S156's institution-hosted interview are small usable-access leads before any video transcription. S153 supplies explicitly licensed annotated call text. These are separate modalities and collections, not a solution to complete Yahoo articles.

S154/S155 offer a broadcast-caption route. [Internet Archive help](https://archivesupport.zendesk.com/hc/en-us/articles/360018359991-Search-A-Basic-Guide) documents caption search. GDELT documents business-channel history, while the community repository lists deposited releases. The IA page required JavaScript, a two-result metadata probe was inaccessible, and Harvard's deposit page returned a robot check. No station counts or caption payload were obtained. Do not bypass those checks or download giant release parts to discover whether relevant shows exist.

Proposed qualification: identify a permitted metadata route, pin the manifest, request at most two known event windows per business station, then compare a few caption segments with the publisher/official event record. Preserve air time, segment offsets, rerun status, archive posting time, caption version and capture time. The inspected parser flattens snippets, so retain raw source offsets through a qualified alternative before intraday replay. If only whole-show text/time is known, restrict its use accordingly; do not assign every utterance the start of the show.
