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


## S044 actual-prefix qualification and safe field routing

Pinned repository revision `3d87f0a8140d6517619d56ad9014f7f6c68abdcb` lists `data/2017_processed.json.xz` (640,040 bytes). A single HTTP 206 request inspected only its first 65,536 compressed bytes with a 300 KB decompression cap and parsed one complete leading record. No yearly corpus or article text was retained; the prefix hash is not a full-file/XZ integrity check. See felix_yahoo_prefix_2026-12-06.json.

The inspected record contains article metadata/body, company/entity enrichments, current/previous/next-day AAPL prices, and generated sentiment/emotion dictionaries. Use an explicit input allowlist, not merely a next_day blacklist. Candidate article evidence fields are authors, title, description, maintext, source_domain, news_outlet and original URL, with provenance timestamps preserved separately. Exclude every precomputed price/return/outcome enrichment from model-visible text; obtain admissible prices from the independently qualified market store. Keep generated sentiment/emotion/entity fields as producer-tagged optional annotations, not expert financial labels or true future direction. Audit the original publisher and entity relevance rather than assuming every Yahoo-hosted item is a relevant issuer event.

The first record's claimed publication is2017-05-01 14:04:36 without a timezone; its claimed download is2017-05-12 10:05:07+00:00, with modification unknown. Do not default the naive clock to UTC or infer the downloaded body equals the original release. The download field is itself a dataset assertion, not independent archived-byte evidence. Seek an original/capture/version corroboration; otherwise route the material to concept/extraction development with limitations, not a clean May1 historical forecast. An independently verified later capture may support a later availability bound for that version, without backdating it.

A future approved small pilot must report topic/entity quality, text completeness, timestamp precision, version corroboration and allowed-use status separately. Restore neither missing dates nor original bodies with a language model. Cleaning cannot manufacture provenance.


## Wayback integrity follow-through: one actual capture-bound example

The exact 2000 FONAR/Business Wire Yahoo replay now has a computed SHA1-base32 matching the CDX payload digest `HKTOEGP4J4MDJZHX3XTWJGPBGIBQCN4Z`. Replay is7,704 bytes with the previously recorded SHA256; the HTML end marker is present. This verifies replay payload identity against the archive index, not original first-public timing, full editorial extraction or a retrieved original WARC record. The CDX length3,510 is not the uncompressed HTML-body length; do not reject the record solely because those sizes differ.

For a later version packet, keep first_available_at null unless independently known, available_no_later_than at the verified capture bound `2000-08-15T05:47:33Z`, and usable_from derived by the declared ingestion delay. A decision before that bound cannot use this version on this evidence alone. Keep publisher attribution and capture IDs. Do not backdate the Yahoo copy to a guessed Business Wire original clock. No article body was persisted or accepted into training by this research check.


### Later S044 pilot fetch contract, not a job executed here

After source/usage approval, fetch only the pinned2017 object first: its recorded complete size is640,040bytes and Git blob SHA1 is `2933007e6c9e4583580e98625537b654a2360dc1`. Set a1MiB compressed ceiling and a separately declared decompression ceiling; stop on excess or unexpected content. Verify the complete Git object digest as SHA1 of `b"blob " + ascii(length) + b"\0" + file_bytes`, store an ordinary SHA256 too, and require successful full XZ integrity validation. The existing prefix check cannot supply those guarantees.

Stream records rather than treating the large yearly arrays as chat input. Select at most25 candidate records for the first schema/version audit; preserve record ordinal, original filename, URL and text hash without assuming filename alone is unique. Keep rejected/unknown counts. Apply the field allowlist before a model sees any record; keep the original enriched row in a restricted provenance store. No financial judgment labels are automatically accepted. Qualify each later year's schema and date distribution separately; the much larger2021–2023 objects are not covered by a2017 schema observation. Never silently truncate an oversized article or “repair” a broken date/number with a model.

## A concrete legacy Yahoo body/version check

The2000 FONAR/BW HealthWire release now has two exact verified replays. Version `_2` captured at2000-08-15T05:47:33Z points to superseding `_3`; the latter was found by one exact CDX query and replayed at20:38:23Z. The later payload matches its CDX SHA1 and has SHA256 `1d8c167bddb3fb6c7829a53ea9ad9ede8067ee130ac6723fb6f4f86be6d65564`. Both pages contain the observed TextStart/TextEnd markers. Their marked body HTML hashes match (`5cc6658a5f137e51dcdbd24a6d04ab23cd680201b16ec077742e552e49cc93f2`), although full-page hashes and embedded wire epochs differ. The normalized body is3023characters; no article body was retained locally. Exact references/method are in yahoo_2000_article_structure_2026-12-06.json.

This gives one specific extraction/version design, not a universal Yahoo parser. Extract only the marked release body after checking both boundaries; preserve title, issuer attribution and metadata separately. Exclude the delayed related-quote sidebar, navigation and footer from article-model inputs. Maintain the original page hash, body hash, extraction version and supersession relationship; deduplicate the shared body for lesson counts while preserving both source versions. On another template, inspect boundaries rather than assuming these markers exist.

The older body has its own demonstrated05:47:33Z bound. Its identity with a later body can be audited without backdating the later wrapper; original first-public clocks remain unverified. A supersession notice must trigger version inspection, not automatic deletion of every earlier version or automatic use of the later bytes at the old byline. Quarantine unresolved material changes for the specific dated task.

Interpretation controls: this is an attributed issuer marketing/distribution announcement, not independent confirmation of completed sales or profitable returns. A US-listed issuer's China business exposure remains potentially relevant to the US-stock mandate; do not classify geography as issuer identity. Source-use conditions, historical price identity and any actual supervised task remain separate qualification steps. This sample does not establish archive-wide completeness or permission to bulk collect Business Wire.

## FNSPID timestamp implementation recheck (S046)

The original sign issue remains in preprocess.py at `4054842ec476953b30ee874d4b7e8eea786a21fa`: explicit negative EDT/EST offsets are added to naive wall times before the output is labeled UTC. Independent controls give18:15EDT→22:15UTC (the inspected arithmetic would say14:15), and07:35EST→12:35UTC (it would say02:35). A date-only input is also returned with an invented midnight UTC clock. Exact source hash/lines and two original expected-value controls are in fnspid_time_recheck_2026-12-07.json. No distributed dataset row or external converter was executed.

Later assigned qualification must identify whether each released source subset used this path, retain raw clocks/abbreviations/precision, and compare a tiny source-stratified sample against original pages. Do not blanket-shift every released row by8/10hours; some rows may have a different origin or already-correct timezone. Parse explicit offsets versus location-based Eastern time distinctly, record abbreviation conflicts and ambiguous DST folds, and preserve date-only values as date-only. Add source-specific missing/parse-error states; do not silently convert an unknown clock to00:00UTC. Run the two controls plus date-only/ambiguous/missing cases before admitting an intraday event.

The article-field allowlist excludes generated future-price enrichments, not legitimately published forward guidance or attributed forecasts inside the original text. Preserve such claims with their source/version/time and conditions. Do not turn every forward-looking number into an outcome label or strip it merely because its target date is later. Its later realized value still belongs in the separate outcome store.
