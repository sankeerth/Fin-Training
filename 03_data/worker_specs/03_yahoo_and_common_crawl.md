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
