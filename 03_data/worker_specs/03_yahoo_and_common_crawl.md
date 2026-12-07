# Worker specification for free Yahoo and archive discovery

## Objective and order

Start with source inventory and metadata. Audit [FelixDrinkall's dataset](https://github.com/FelixDrinkall/financial-news-dataset) before attempting a broad crawl; its license file is CC BY-NC-SA 4.0, so do not treat it as an unrestricted commercial-training corpus. Record the HF mirror revision and publisher rights separately. Other large corpora are separate candidates, not interchangeable mirrors.

## Metadata and fetch design

For CC-MAIN, enumerate crawl collections from the official index listing and query each selected collection using [CDXJ documentation](https://commoncrawl.org/cdxj-index). Partition Yahoo article URL prefixes; store URL, capture timestamp, status, MIME, digest, WARC filename, offset and length. Handle pagination and checkpoint collection/prefix/page. A single failed query or zero result is not proof that all history is absent.

After permitted records are selected, retrieve only their required WARC byte ranges and validate record identity, response status and decompression. If range reads are unsupported, report that dependency instead of downloading enormous WARC files automatically. No full CC-NEWS scan is authorized by a CC-MAIN pilot.

## Cleaning

Preserve captured_at, published_at_claimed, updated_at_claimed, date_precision and availability_basis separately. Use reviewed Trafilatura/news-please components; compare extracted numbers and negations to source evidence. Reject consent pages, paywall stubs, nonfinancial material and missing bodies. Preserve article versus summary type. Keep future-price fields outside all prompts and extracted evidence.

## Limits and outputs

Metadata-first, then at most 25–50 permitted bodies for an explicitly requested pilot. Deliver year/publisher counts, representative examples, failure log, duplicate clusters, rights status and a reproducible manifest. Public preview inspection in the research pass is not a completed download test; a sample CDXJ query was inaccessible through the research tool and still needs execution-environment validation.

## Additional scope for an execution worker

Check archived legacy Yahoo URL paths as well as the current /news/ prefix; a modern-only pattern can miss older material. Start with a small inventory of historical homepage/section captures, not an unbounded all-host query. Common Crawl capture history starts in 2008; pre-2008 publication coverage requires separate evidence. The Internet Archive [CDX server documentation](https://github.com/internetarchive/wayback/tree/master/wayback-cdx-server) supports prefix matching, limits and pagination, but public service access and content permissions require separate checks. Stop and report access failures; do not change identities or bypass controls.

For combined corpora, enumerate upstream subsets first. A 1990–2025 range across many publishers is not decades-long Yahoo coverage. Preserve original precision and unknown availability; a convenient next-session anchor cannot recover a missing release time. No body acquisition should proceed merely because an aggregate card says research data.

## Additional cheap-discovery checks

Inspect a pinned community news index before any raw CC-NEWS scan. The ccrawl client documents automatic fallback to WARC scanning; prohibit that fallback in a bounded metadata task unless an explicit byte/time budget is supplied. Its public index card/manifest was inaccessible in the research tool, so existence/coverage is not yet a passed extraction test. Confirm partial-month reporting and compare indexed shards to the provider's expected WARC manifest.

For domain filters distinguish exact url_host_name (finance.yahoo.com) from registered domain (yahoo.com). For nearest-date capture functions explicitly reject captures later than decision time. Do not interpret a wrong-domain or partial-index zero result as absence of Yahoo content. Exclude Yahoo-Finance-News/FineWeb2025 from this task: its card is a general FineWeb-Edu derivative rather than a Yahoo news archive.

## S044 field routing and S045 preview caveats

For the FelixDrinkall corpus use an allowlist, not serialization of the complete JSON record. Candidate observations are original maintext/title plus source/version metadata. Keep next-day prices, next-day returns and direction labels in an outcome store only. Same-day close is also unavailable to a pre-close decision. Previous calendar-day fields need trading-session verification. Treat publisher sentiment/emotion scores as derived annotations whose model/provenance is recorded; they are not human truth.

The schema explicitly defines related_companies as industry-related, whereas mentioned_companies refers to mentions. Do not assign a direct company-event label to every related ticker. Preserve stable identity versus then-valid ticker strings. Validate timezone basis: a field described as UTC can still appear as a naive example string. Do not infer a timezone from the current workstation.

S045's public viewer exposes only a subset of the multi-million-row collection. Its visible 2004 examples include republished Engadget content, and one date is malformed as 1-11-30. These are neither proof of a complete 2004 Yahoo finance archive nor permission to guess the broken date. Classify original publisher, hosting domain, relevance and availability separately. Financial relevance must retain meaningful company/technology news while excluding unrelated entertainment; a domain-only rule is inadequate.

## S137 metadata-first pilot: concrete next handoff

Use the [published US folder](https://huggingface.co/datasets/defeatbeta/yahoo-finance-data/tree/main/data/US) and pinned spec, not legacy flat data paths from old examples. Start with three prespecified tickers and metadata-only queries within a declared byte/time ceiling; fetch at most a few distinct stories/transcripts after inspecting the plan. Record missing bodies, publisher, report_date precision, canonical URL/UUID, fiscal period and source availability evidence. A transcript call/report date is not proof of transcript publication time. Unknown timing can still support educational extraction, with replay eligibility withheld.

The schema describes structured paragraph/speaker data, but the viewer is disabled and no actual record was acquired here. Verify content fidelity against originals and preserve promotional/recommendation language as attributed claims, not trade labels. Reject automatic analyst-score-to-trade supervision. Keep current company profiles/statements out of historical packets without vintage evidence.

The selected client news accessor documents one article repeated per related ticker and separates metadata listing from body retrieval; reuse that split after pinning. Its selected accessors have no decision cutoff argument. Add our availability gateway rather than assuming a convenient API is historical-safe. Do not invoke optional AI analysis functions during collection; that is teacher generation with separate costs and review.

Observed S137 dataset revision: `092dd5a18a82286196e6badb4d884182a59b1ea7` from its public commit page. The history is compacted with no parent there, so do not assume past file revisions remain reconstructible. The exact pinned spec page was inaccessible through the research tool; revalidate its identity before a worker query. Current-main spec hashes are useful evidence but are not a substitute for that check.

## Newly passed bounded access check and added acceptance rules

The [December 5 access record](../../07_research/access_probes/yahoo_common_crawl_2026-12-05.json) contains a real legacy Yahoo CDX record and a successful single-record WARC range request. Use it as an interface example, not an accepted training article or evidence of global coverage. The 68,843-byte response returned HTTP 206 and the expected Content-Range; the record is marked `WARC-Truncated: length`. Claimed article publication precedes capture by about ten months. The other sampled legacy URL was unrelated parenting content.

Require HTTP 206 and exact requested interval/length for a range pilot; if the server returns a full-file 200, close without reading the archive body. Bound compressed and decompressed bytes separately. Check gzip completion, WARC record type/target/date, HTTP response, payload structure and independently recomputed digest when implementing the parser. A matching digest string in two metadata fields is not a recomputed checksum. Preserve truncation flags, and quarantine incomplete/ambiguous text until inspected. Record any HTTP content decoding/normalization explicitly.

The CDX `limit` bounds returned rows, while `pageSize` addresses compressed index blocks. Neither is a per-year article count. Recent `/news/*` no-match responses are not proof that legacy `/blogs/*` paths lack articles; a timeout is different from an explicit no-match. Reuse the official API documentation, checkpoint small prefix/collection requests, and do not repeatedly retry failed endpoints or fall back to a full WARC scan. No new bulk permission follows from this successful one-record check.

## Pinned S137 footer qualification, December 6

Use revision `9e98361720843930674ae88f12f226c332862c31` for a reproducible candidate pilot. Its README and `spec.json` were actually read; the earlier inaccessible pinned-spec status applies to the older revision, not this one. [Evidence](../../07_research/access_probes/defeatbeta_metadata_2026-12-06.json) records exact file sizes, provider hashes and successful range results. News is 1,611,081,503 bytes and transcripts 2,314,937,718 bytes at this revision; neither whole file nor any data row was acquired.

For news, the final eight bytes returned HTTP 206, `PAR1` magic and little-endian metadata length 645,883. The subsequent 645,891-byte metadata-plus-trailer range succeeded. SHA-256 of the **645,883 metadata bytes excluding the eight-byte trailer** matches the advertised footer hash. The advertised `footer_size` follows that metadata-only convention. Do not hash metadata plus trailer or confuse this check with verification of the whole 1.6 GB file. The transcript footer has only advertised metadata; it was not fetched.

Next worker pilot: use a qualified Parquet reader to parse this metadata and inspect row-group counts, column chunks, compression and available statistics. Propose a retrieval plan before reading row groups. Initial proposed budget: at most 3 MiB of metadata, then at most 25 MiB of data traffic for a prespecified three-ticker/time-window sample. These are ceilings, not targets or authorization for a full scan. If sparse selection cannot be performed within the ceiling, stop that route and report the layout/cost dependency; do not install or automatically invoke another client that reads everything. No full-corpus `min/max` query or unrestricted pandas read.

After checking that the query plan and source access fit this bounded research scope, a row pilot can test original URL/UUID, publisher, report-date precision, paragraph/speaker structure, duplicates and fidelity. Metadata hashes prove byte identity for the selected revision, not correctness, complete coverage or historical availability. The card's broad Yahoo/Nasdaq/Treasury description is not a universal lineage statement: per-dataset descriptions also name other providers. Keep news, calls, financial statements and auxiliary vendor-derived series separate.

## Wayback legacy-host pilot now has working examples

[The saved example](../../07_research/access_probes/yahoo_wayback_2026-12-06.json) contains successful exact CDX/replay requests for Yahoo Finance in February 2000, a legacy Business Wire section and one article in August 2000. Start from observed `biz.yahoo.com`, `fnews.yahoo.com` and `dailynews.yahoo.com` links instead of assuming today's `/news/` namespace reaches every era. Preserve section/navigation versus article content and original publisher identity.

The broad legacy-prefix query timed out while exact requests succeeded. Keep per-request timeout and byte ceilings, no unbounded retry/crawl fallback, and do not infer no history from timeout. An exact article replay is a feasibility sample, not permission to enumerate/replay an entire publisher. Preserve capture timestamp and resolved replay target; do not accept an automatic nearest future capture as then-known evidence. The saved 7,704-byte replay hash identifies that response, not original publication bytes or independent WARC integrity. No body from this check is an accepted training record.

Once archive identity/content are qualified, an older preserved version can conservatively be routed no earlier than its capture time, rather than being unusable forever because the exact first-release time is unknown. This establishes a conservative availability bound for that version, not actual original publication time. Do not pull later versions or live embedded data/images into the older packet. Each required embedded resource needs its own qualified capture/version; reject unresolved dependencies rather than filling them from today's web.


## Review correction: version table and usable counts are required

Use worker 10's article-version schema, not a single published_at column. Preserve exact body/headline hashes, claimed publish/modify clocks and precision, capture, earliest demonstrated public availability, proof reference, syndication parent and declared ingestion delay. A capture only proves its own version no earlier than capture. A wire original and a Yahoo copy are separate versions. Neither a headline-only fallback nor a next-day delay repairs unknown silent edits.

Return counts by source/year/horizon at every qualification stage, including timestamp failures and decision-ineligible records. Material that fails dated replay can remain concept/reference text under its conditions, with that route explicitly recorded. Do not equate a large corpus row count with historically usable forecast inputs.
