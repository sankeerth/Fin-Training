# Source catalog and qualification

The main index catalogs sources, categories and access routes. The separate individual_sources.csv records author/institutional candidates. Current counts are generated in [PROJECT_STATUS.json](../07_research/PROJECT_STATUS.json). These are discovery and selection records, not acquired corpora or an exhaustive inventory. Inspection status and access/rights status are separate fields. Paid sources remain gap candidates; credible free and openly licensed sources have priority.

Read free_first_source_policy.md, free_archive_access_plan.md and news_and_social_sources.md for access decisions. Read data_design.md for schemas and point-in-time rules; worker_specs contains source-family instructions for later smaller-model execution. No bulk data has been acquired.

For each selected product record exact coverage by field/instrument, frequency, timestamps/revisions, identifiers, missingness, rights for training/retrieval/derived artifacts/redistribution, delivery method, current limits/costs, sample QA and selection decision. Public accessibility and uploader license tags do not establish complete rights chains. Metadata-only corpus previews are not extraction tests.

Priority order: official releases and filings; vetted free market/news corpora; usable education and author material; qualified free options products; paid gap filling only after alternatives are assessed. Do not buy redundant feeds or treat every candidate as necessary.

Use [capability/source readiness](capability_source_readiness.csv) to see how source qualification connects to each evaluation and training capability.

The [book catalog](book_index.csv) has 66 book/edition records. Read [books and curriculum](books_and_curriculum.md) for the free-first shortlist, full-versus-partial access findings and teaching/evaluation routing. [Worker 09](worker_specs/09_books_and_reference_texts.md) specifies a bounded chapter pilot. No book payload or companion dataset was acquired.


## Catalog schema and version-level evidence

`source_index.csv` uses controlled `verification_status` values `lead` and `evidence_recorded`. The latter means some inspection evidence is recorded, not that acquisition, training or replay is approved. Exact review depth, access failures, samples and caveats remain in `verification_detail`. Controlled dispositions are `prioritize_qualification`, `optional`, `redundant`, `unsuitable`, `unresolved` and `paid_gap_candidate`; `disposition_detail` preserves the earlier specific decision. This conservative normalization makes filtering reproducible without promoting a README or catalog entry into an accepted corpus. New records must use the same vocabulary.

Source-level history cannot establish article-level availability. Worker 10 defines the required version table, first-proven-public time, hash, syndication lineage and usable-count report. Worker 03 handles archive access. A Monday byline and Friday capture do not prove Tuesday availability. Current counts are generated in [PROJECT_STATUS.json](../07_research/PROJECT_STATUS.json), not inferred from dated narrative notes.

The [US equity/index history plan](us_equity_history_plan.md) separates SPY/S&P500, Nasdaq Composite/Nasdaq100/all-listed universes, tested old index samples, historical membership candidates, price/action gaps and finite preparation instructions. Read it with worker08 before a long-history job.
