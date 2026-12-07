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
