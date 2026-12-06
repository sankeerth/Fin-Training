# Collection and cleaning worker specification template

Use one completed specification per selected source. This template is not an executable collection authorization. Smaller models should execute bounded deterministic steps and escalate ambiguous financial judgments.

## Objective and scope

Source ID, capability supported, intended use (CPT/SFT/retrieval/eval), approved access method, authorized date range and instruments, content types, budget and stop conditions. Include evidence of allowed storage and use; unresolved rights block acquisition, not independent research.

## Fetch contract

Exact API/product/version, credential handling without logging secrets, query partitions, pagination, quotas, retries, resumable checkpoint format, provider IDs, expected counts where available, request log and completeness report. Treat 403 or paywall responses as access failures rather than content. Never bypass restrictions.

## Raw schema

source_id, provider_record_id, original_publisher, canonical_url, original_url, author/speaker, language, instrument_ids, published_at, updated_at, event_at, first_available_at, fetched_at, original_timezone, revision_id, content_hash, rights_reference, raw_reference. Unknown timestamps stay null with a reason; never invent them from a URL.

## Transformation contract

Preserve raw evidence; normalize encoding/timezones and identifiers; remove boilerplate using documented rules; retain tables, units, negation and quotes; flag extraction failures. Exact dedup then near-duplicate/event grouping with audited thresholds. Preserve economically meaningful article updates. Record every transformation version.

## Quality checks

Require schema validity, stable IDs and hashes for all accepted records; no silent truncation, missing-body substitution or hallucinated fields. Report duplicates, date coverage, missingness, parsing failures and price/corporate-action inconsistencies as applicable. Review a stratified sample across years/events/edge cases before scaling. Numeric tolerances and acceptable error rates must be chosen per source, not invented by the worker.

## Labeling and split controls

Keep outcomes separate; enforce as-of input boundaries. Deduplicate and group before final split assignment. Quarantine held-out examples. Derived labels carry rubric version, producer, confidence and audit status. Do not use subjective teacher judgments as verified facts.

## Delivery and escalation

Deliver manifest, schema summary, counts by date/source, audit examples, rejected records with reasons, coverage gaps and reproducible commands/configuration. Escalate access changes, unknown license, unexplained count gaps, conflicting timestamps, uncertain corporate actions and semantic extraction errors. Pilot-only scope until its acceptance checks are reviewed.
