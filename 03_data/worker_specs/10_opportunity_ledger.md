# Worker specification: opportunity, input-version and outcome ledgers

## Purpose and boundaries

Prepare an evaluator-owned small pilot manifest from approved sources. This is a specification, not a bulk acquisition request. No model training, automatic strategy labels, arbitrary universe backfill or brokerage operations. Follow the ordered roadmap. Custodian roles must be declared; labels in JSON cannot establish actual independent ownership.

## Eligibility and decision schedule

Receive an approved instrument universe, exact session calendar, release family, date range, decision rule, target/horizon, adjustment policy and split boundaries. Proposed first slice is SPY plus scheduled BLS employment releases and 20-session total returns. Confirm availability first. Select every scheduled eligible event as of that date, without inspecting future outcomes. Do not filter to large surprises, big moves, surviving names, successful extraction or contracts visible today. A broader changing universe uses a rule fixed in advance but membership computed as of each date; it is not today's constituents projected backward.

If an expected release/version or market observation is absent, record the scheduled opportunity and exclusion/missing reason. Eligibility exclusions use only information allowed by the registered rule; late discovery of missing data must remain visible in coverage reports. Free prices without delistings limit the applicable universe/claims; they are not a repaired all-stock panel.

## Three stores and schema 1.0

`opportunities.json` contains schema_version, ledger_id, custodian, frozen_at, evaluation_mode (`retrospective_diagnostic` or `prospective`), one target_contract, and records. The contract specifies kind (`binary` or `quantile`), target_definition_id, units, price_basis, calendar_id, horizon_sessions, lower_bound and upper_bound (explicit null means unbounded). A simple total return has lower bound -1; a log return does not. Binary bounds are 0/1. Do not reuse a target ID after changing any definition.

Each record: forecast_id, instrument_id, event_id, session_key (decision session, YYYY-MM-DD), forecast_at, target_at, mature_at, inputs, and the frozen numerical baseline (`baseline_probability` or `baseline_quantiles`). Each input has input_id, first_available_at, availability_basis and content_sha256. Preserve a separate raw-version manifest linking each hash to exact original records and revisions. Future outcomes and answer keys must be inaccessible to feature/model workers.

`outcomes.json` is separately owned, with schema_version, ledger_id, custodian, as_of and one record per registered opportunity. Record forecast_id and status: resolved, not_yet_mature, matured_unresolved or unresolvable. Resolved rows require outcome and resolved_at; other rows have null outcome and unresolved/censored rows require a reason. This initial scorer handles terminal targets resolved no earlier than registered maturity; early-resolving barrier events need a separately qualified contract. Do not change pending/censor rules to improve a result.

`predictions.jsonl` contains only forecast_id plus probability or quantiles. No outcome, baseline, eligibility or maturity fields. Preserve checkpoint/system manifest and raw generations separately. Unknown/duplicate IDs fail the run; absent predictions remain missing on the evaluator's denominator. Parse failures must be recorded as invalid/missing under the runner's fixed policy, never silently repaired using a stronger model.

The scorer checks declared input availability against the decision, but cannot prove the evidence was actually public or that all inputs were logged. Independently verify a stratified sample against raw source versions before accepting the ledger. JSON/schema correctness is not economic validity.

## Article-version records

One row per content version, not just URL: version_id, parent_document_id, publisher, canonical_url, syndication_parent_id, claimed_published_at, claimed_modified_at, original_timezone, timestamp_precision, capture_at, content_sha256, earliest_proven_available_at, availability_evidence_type, availability_evidence_reference, assumed_ingestion_delay_seconds, usable_from, raw_reference, extraction_version, version_status and exclusion_reason.

`usable_from = earliest_proven_available_at + declared delay`, never the earlier byline merely because it looks plausible. Unknown earliest evidence means ineligible for dated replay. A capture alone proves those bytes at capture, not unchanged earlier publication. A separately preserved original wire version has its own ID/time; it does not backdate the Yahoo copy. Keep meaningful updates and corrections separate. Headline-only material has its own hash/timing and is not automatically earlier or safe.

Report discovered, retrieved, body-complete, date-qualified and decision-usable counts by source, year and proposed horizon. Include all exclusions and denominators. Distinguish metadata from body access and availability from permitted use.

## Features and labels

Past-only transforms fit on training data only; feature windows end by decision. For each input, assert first_available_at <= forecast_at; code rejects future timestamps, but the worker must also trace hidden joins, revisions, scalers and normalization. Compare prefix-only calculations with full-history implementations to catch indicator/adjustment look-ahead. Keep outcome calculation code and raw audit references outside model input paths.

Purging follows actual label intervals, not a guessed fixed row gap. Teacher text, calibrators and estimator tuning obey the same time cap as the student version. Retrospective model exposure uncertainty remains explicit even when data timing passes.

## Delivery and acceptance

Deliver the three stores, immutable raw/version manifest, eligibility log, coverage/exclusion report, split and dependency report, timeline table, and scorer commands/results. Do not invent effect thresholds or acceptable missingness. Freeze thresholds from development before the final test. No unresolved chronology, target, adjustment or label mismatch is acceptable in accepted pilot rows; unresolved cases remain visible outside resolved score denominators. No synthetic fixture counts as an acquired market episode.
