# Worker specification for official filings

## Scope and access

Proposed pilot only. Start with SEC submissions and a small set of original 8-K/10-Q/10-K records, not all filings. Use official submissions/archives and optionally a reviewed SEC client. Read the current [SEC API documentation](https://www.sec.gov/search-filings/edgar-application-programming-interfaces) and fair-access requirements before execution. Preserve a descriptive user agent, pace requests, back off and cache. No proxy rotation or credential logging.

## Fetch and normalize

Build a manifest keyed by CIK, accession, form and original document URL. Save filing/acceptance timestamp, report period, amendments, content hash, fetch time and release availability. Never treat report period end as public availability. Keep original filings separate from current aggregate company facts; amendments/restatements must not replace earlier records in replay.

Extract relevant event sections/tables, retaining page/section evidence, units, dimensional context and original XBRL tag. Treat issuer press releases and attachments as distinct linked documents. Do not merge financial facts merely because their tag names match when periods, units or dimensions differ.

## Pilot checks and output

Use a small stratified set including an amendment, after-close release and competing units. Verify every accepted record's accession/CIK, chronology and evidence location. Recompute selected ratios independently. Deliver a manifest, schema, extraction examples, rejected/ambiguous records and a timing report. Later bulk JSON/quarterly numeric datasets are optional, not required for the first pilot. Exact source record selection and size are chosen when collection is requested.

## Stop and escalate

Missing acceptance timestamp, extraction that loses negation/numeric units, conflicting amendment links, unknown filing identity or repeated access failure. Never invent a missing fact. Send financial interpretation disagreements for review rather than labeling them automatically.

## Historical depth, alternate reports and index versions

The official SEC access guide describes public filing indexes from 1994Q3, while the current full-text search describes coverage since 2001. XBRL/company-facts coverage is another era. Do not infer absent 1990s filings from a newer search interface or use current aggregate facts as a historical first version. The SEC also documents post-acceptance correction/deletion behavior: quarterly/full indexes are periodically rebuilt, while older daily indexes may retain an earlier entry. Record index capture/version and reconcile accession/document identity; a today's index is not an immutable original universe.

S234 is a complementary public report route: the inspected Apple page lists report years 1994–2025, and its linked 1994 PDF was recognized as 73 pages. Report year and filename do not establish release date or whether an item is a shareholder report, 10-K or both. Match issuer/form/version to SEC or original issuer evidence before using it for a historical decision. No PDF acquired in this check.

S235 separates NARA CIN company metadata, PSS Form 144 proposed sales and a 1992–1996 EDGAR catalog series. The documented 1972–1993 gaps belong to PSS, not automatically to CIN or all SEC filings. Proposed sale is not completed transaction. Catalog metadata is not a complete searchable financial-statement body; qualify exact file/codebook/access before requesting any content.

S236 gives a concrete smaller historical education route through Columbia's `culcorporatereports` Internet Archive collection. [Evidence](../../07_research/access_probes/historical_company_sources_2026-12-06.json) lists one actual item and advertised PDF/OCR filenames/sizes. The institution's report count and the API's item count have different units. Segment by actual document/page/period; a serial's start year is not every page's date. Keep old accounting definitions, currencies, units and digitization/OCR errors visible. No full collection scan, OCR or download is part of current research. These selected old companies cannot define a survivorship-safe market panel.

## Acceptance, legal filing date and public availability are separate

Preserve report period, raw acceptance text, interpreted acceptance instant, legal filing date, public-dissemination/availability evidence and collector receipt separately. Attach timezone interpretation, precision, evidence class and conversion version. An accession can appear under several CIKs; preserve those relationships while reconciling the accession's one acceptance event. Do not deduplicate an amended filing into its earlier original accession.

The SEC's [filing-status guidance](https://www.sec.gov/submit-filings/filer-support-resources/how-do-i-guides/determine-status-my-filing) distinguishes most after5:30p.m. submissions from form-specific later-cutoff exceptions and next-business-day dissemination. That inspected page is dated June2024; qualify the applicable form/era and current manual before applying an exception list. Acceptance does not automatically make the document a same-evening public input. A separately published issuer release has its own identity/bound and cannot backdate the entire filing.

The [official webmaster FAQ](https://www.sec.gov/files/about/webmaster-faq.htm) states there is no first-sec.gov-availability timestamp. Its usual1–3minute lag is not a guaranteed upper bound. Do not set a demonstrated availability bound to acceptance plus3minutes merely because that is typical. If no actual dissemination/receipt evidence exists, declare the historical granularity/assumption, predeclare conservative eligibility and sensitivity checks, and retain the limitation; do not claim verified second-resolution availability. Ingestion delay follows public availability rather than replacing it.

## S258: bounded correction-reference qualification

[iangow/sec_submissions_data](https://github.com/iangow/sec_submissions_data/tree/969c8c07bb3bd8201bc6fc22a8358e29acf21422) supplies a dated manifest, corrected metadata and supporting clock/audit assets. Only its small manifest/license and a4KiB audit-sample CSV prefix were inspected here. The manifest's hash matches GitHub's declared release-asset digest; no full dataset hash was independently computed. The September30 snapshot was published October1,2026. Current release links are not immutable snapshot IDs.

The author reports mixed raw-clock interpretations, even with Z suffixes; do not infer one convention for all rows or one CIK. Their corrected field is still an acceptance time. Keep raw text and classify evidence: direct header observation, exact uncontradicted clock pair, supported prior snapshot, provisional inference or unresolved fallback/date-only. These classes are not interchangeable. In particular, prior-snapshot support is not a direct independent header check for every row. Preserve contradictions and unknowns; do not use a fallback as an anchor for further automatic corrections.

Next assigned job: inspect only the dated manifest and a predeclared tiny accession basket, including summer/winter, UTC-date change, late transmission, duplicate accession/CIK, amendment and old date-only cases. Compare original header/index evidence and correction provenance; report inaccessible references separately. Two index checks attempted here were inaccessible, so the author's per-row correction/audit has not been independently reproduced. Do not copy their reported audit accuracy into our acceptance statistics.

The default fetch-reference command would acquire a1.235GB corrected table and substantial evidence files; do not execute it for this metadata pilot. Propose a permitted selective read only after inspecting physical layout and a hard traffic ceiling, or use tiny official accession checks. Do not install a reader, clone the full warehouse or create thousands of SEC requests under this assignment. Current tickers/addresses/former-name companions are not automatically a historically valid trading universe.

The reference project's useful audit design freezes candidate corrections before a random independent header audit and keeps unavailable headers outside the verifiable denominator. Reuse that separation when our own bounded pipeline is ready: audit evidence must not silently repair the candidate being scored, and a bound among verifiable records does not cover unresolved records. Later corrections create a new candidate/version. Source-specific evidence and limits are in sec_timestamp_reference_2026-12-07.json.

A selected runtime-code follow-up pinned iangow/sec_submissions at `6427ef72f722eee736fd38f1717cc62792cb5e47`. `_infer.py` uses consistent accession anchors, file-level rules and validation-conflict rejection; response-version grouping depends on its versioned flag. It can propose a rule from the consistent anchors available, without an independent guarantee for every unobserved row. Check actual caller/configuration before reuse. Even many consistent examples do not prove that a source response has no mixed encodings. Keep provisional file inference outside the strictly verified intraday pool until row-level evidence qualifies it.

Selected tests explicitly cover unknown midnights, changing response versions and conflicting evidence. The SGML collector also validates queue/settings on resume and offers an index fallback. Reuse those test/manifest patterns under our finite traffic budget; no external code or tests ran here, and the full package/call graph/license was not audited. Details/hashes are in sec_timestamp_runtime_review_2026-12-07.json.
