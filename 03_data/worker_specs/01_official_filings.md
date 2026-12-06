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
