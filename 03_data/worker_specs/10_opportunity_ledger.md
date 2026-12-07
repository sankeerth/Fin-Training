# Worker specification: opportunity, input-version and outcome ledgers

## Purpose and boundaries

Prepare an evaluator-owned small pilot manifest from approved sources. This is a specification, not a bulk acquisition request. No model training, automatic strategy labels, arbitrary universe backfill or brokerage operations. Follow the ordered roadmap. Custodian roles must be declared; labels in JSON cannot establish actual independent ownership.

## Eligibility and decision schedule

Receive an approved instrument universe, exact session calendar, release family, date range, decision rule, target/horizon, adjustment policy and split boundaries. Proposed first slice is SPY plus scheduled BLS employment releases and 20-session total returns. Confirm availability first. Select every scheduled eligible event as of that date, without inspecting future outcomes. Do not filter to large surprises, big moves, surviving names, successful extraction or contracts visible today. A broader changing universe uses a rule fixed in advance but membership computed as of each date; it is not today's constituents projected backward.

If an expected release/version or market observation is absent, record the scheduled opportunity and exclusion/missing reason. Eligibility exclusions use only information allowed by the registered rule; late discovery of missing data must remain visible in coverage reports. Free prices without delistings limit the applicable universe/claims; they are not a repaired all-stock panel.

## Three stores and schema 1.1

`opportunities.json` contains schema_version, ledger_id, custodian, frozen_at, evaluation_mode (`retrospective_diagnostic` or `prospective`), one target_contract, and records. The contract specifies kind (`binary` or `quantile`), target_definition_id, units, price_basis, calendar_id, horizon_sessions, lower_bound and upper_bound (explicit null means unbounded). A simple total return has lower bound -1; a log return does not. Binary bounds are 0/1. Do not reuse a target ID after changing any definition.

Each record: forecast_id, instrument_id, event_id, session_key (decision session, YYYY-MM-DD), forecast_at, target_at, mature_at, inputs, and the frozen numerical baseline (`baseline_probability` or `baseline_quantiles`). Each input has input_id, content_sha256, availability_basis, first_available_at (known actual first-public clock or null), available_no_later_than (established conservative availability bound), ingestion_delay_seconds (nonnegative integer), and usable_from. The code requires usable_from = available_no_later_than + ingestion delay and usable_from <= decision. A known first-public clock must not exceed the bound. A capture is a bound, not an invented first-public clock. Preserve a separate raw-version manifest linking each hash to exact original records and revisions. Future outcomes and answer keys must be inaccessible to feature/model workers.

`outcomes.json` is separately owned, with schema_version, ledger_id, custodian, as_of and one record per registered opportunity. Record forecast_id and status: resolved, not_yet_mature, matured_unresolved or unresolvable. Resolved rows require outcome and resolved_at; other rows have null outcome and unresolved/censored rows require a reason. This initial scorer handles terminal targets resolved no earlier than registered maturity; early-resolving barrier events need a separately qualified contract. Do not change pending/censor rules to improve a result.

`predictions.jsonl` contains only forecast_id plus probability or quantiles. No outcome, baseline, eligibility or maturity fields. Preserve checkpoint/system manifest and raw generations separately. Unknown/duplicate IDs fail the run; absent predictions remain missing on the evaluator's denominator. Parse failures must be recorded as invalid/missing under the runner's fixed policy, never silently repaired using a stronger model.

The scorer checks declared input availability against the decision, but cannot prove the evidence was actually public or that all inputs were logged. Independently verify a stratified sample against raw source versions before accepting the ledger. JSON/schema correctness is not economic validity.

## Article-version records

One row per content version, not just URL: version_id, parent_document_id, publisher, canonical_url, syndication_parent_id, claimed_published_at, claimed_modified_at, original_timezone, timestamp_precision, capture_at, content_sha256, first_available_at (nullable), available_no_later_than, availability_evidence_type, availability_evidence_reference, assumed_ingestion_delay_seconds, usable_from, raw_reference, extraction_version, version_status and exclusion_reason.

`usable_from = available_no_later_than + declared delay`, never the earlier byline merely because it looks plausible. No qualified availability bound means ineligible for dated replay; unknown actual first-public clock can remain null if a later bound is established. A capture alone proves those bytes at capture, not unchanged earlier publication. A separately preserved original wire version has its own ID/time; it does not backdate the Yahoo copy. Keep meaningful updates and corrections separate. Headline-only material has its own hash/timing and is not automatically earlier or safe.

Report discovered, retrieved, body-complete, date-qualified and decision-usable counts by source, year and proposed horizon. Include all exclusions and denominators. Distinguish metadata from body access and availability from permitted use.

## Features and labels

Past-only transforms fit on training data only; feature windows end by decision. For each input, assert usable_from <= forecast_at; code rejects future timestamps, but the worker must also trace hidden joins, revisions, scalers and normalization. Compare prefix-only calculations with full-history implementations to catch indicator/adjustment look-ahead. Keep outcome calculation code and raw audit references outside model input paths.

Purging follows actual label intervals, not a guessed fixed row gap. Teacher text, calibrators and estimator tuning obey the same time cap as the student version. Retrospective model exposure uncertainty remains explicit even when data timing passes.

## Delivery and acceptance

Deliver the three stores, immutable raw/version manifest, eligibility log, coverage/exclusion report, split and dependency report, timeline table, and scorer commands/results. Do not invent effect thresholds or acceptable missingness. Freeze thresholds from development before the final test. No unresolved chronology, target, adjustment or label mismatch is acceptable in accepted pilot rows; unresolved cases remain visible outside resolved score denominators. No synthetic fixture counts as an acquired market episode.

## Small pilot feature contract: avoid a deliberately weak comparator

Before model calls, fix the fields in every arm and their availability. A uses only the registered past-only market/calendar features. B adds deterministic text counts/change flags plus any source numbers that an approved cheap table/regex parser can reliably extract from the same release. Document parser failures and its exact rules. Do not withhold readily available structured release values from B merely to make C look useful.

C adds a small fixed LLM extraction schema from exactly that text. Candidate fields include survey/reference period, explicitly reported current payroll change and revisions, unemployment/participation/earnings measures with units, and attributed qualitative assessments where directly stated. Include evidence spans and missing flags. If B already extracts a field, retain the matched comparison; duplicating it in C does not create new independent information. Any claimed gain from C must survive the stronger cheap-parser control. A numerical field copied incorrectly or unsupported qualitative claim is an extraction error, even if the downstream forecast happens to win.

Freeze all schemas on development and cap effective context/tokens. Full-document versus truncated-document comparisons are distinct conditions. Strip outcome tables, later annotations and curator verdicts from model input; store originals for evaluation. Do not ask the extraction model to retrospectively explain realized returns or output an inferred future direction into an allegedly factual feature column.

For comparisons, the worker delivers one row per eligible decision with all three arms' input hashes, missingness flags and fit/evidence boundaries. The untouched model, deterministic parser and numerical estimator must not choose a different test population. Failures remain counted. Reusing one monthly text across many daily rows creates dependence; those rows are not independent news events.


## Paper archives versus later web captures

Do not equate a 1966 paper release's later digitization date with its original public issue date, or assume a printed date proves an exact clock. A qualified archival original and bibliographic issue record can support date-level historical availability; document the source/version chain and conservative daily eligibility rule. Leave actual first-public time null when unknown. A present-day mutable web page with an old byline is weaker evidence and cannot borrow the original paper/wire date automatically. Capture-only versions become usable at their capture-bound plus delay. Preserve evidence class and precision so an end-of-day assumption is never presented as verified intraday availability.

Schema 1.1 explicitly separates first-public clock, demonstrated bound and operational usable time. Older 1.0 ledgers lack that distinction and are rejected rather than silently interpreted. This change affects engineering fixtures/specifications only; no acquired market ledger existed to migrate.


Source status fields are evidence to verify, not final truth: a vendor can keep a stale past close while still marking an event open. Preserve the registered target/maturity rule, source corrections, observation and resolution times, and adjudication reason. Do not silently nullify an already registered losing opportunity. Resolution corrections create a new outcome snapshot/hash and an explicit changed-record report; compare systems on the same snapshot.
