# Worker specification: books and reference texts

Status: proposed bounded handoff, not executed. Read book_index.csv, books_and_curriculum.md, data_design.md and the post-training record template. The assistant supplies the curriculum; the worker performs only the authorized small pilot before requesting any expansion.

## Inputs and selection

Start with three teaching units: one OpenStax finance section, one FPP3 validation section and one existing official OIC/OCC/Cboe options lesson. Select units addressing the pilot's assigned capability; do not ingest unrelated chapters to satisfy volume. Record book/source ID, title, author, edition/printing, official landing, actual file or section URL, capture date, section/page range, errata reference, access extent and concise use conditions. For dynamically updated HTML preserve a content hash and immutable captured original when acquisition is authorized.

Use only the established author/publisher route. Stop an inaccessible route, record its status, and use the qualified HTML alternative if available. Do not search mirrors to bypass a denial, submit instructor/sample forms, request protected solution manuals or infer that a code license covers book prose or example market data. Welch edition 4 remains conditional on its actual attribution requirement; do not include it by default.

## Extraction schema

Keep document and lesson records separate. Each lesson has capability, concept, source section, assumptions, definitions, symbols and units, equations with their adjacent explanation, table/figure references, historical examples with dates, claim type, independent verification method and unresolved issues. Claim types include identity, model-dependent result, empirical observation, author heuristic and anecdote. Preserve the distinction in downstream prompts.

Do not flatten equations into plausible prose when PDF extraction fails. Preserve minus signs, superscripts, subscripts, decimal points, inequality directions, annualization factors, rates-versus-percent units and share/contract multipliers. Retain diagram dependencies; if a figure is needed but not reliably extracted, mark the lesson unusable for text-only generation. Source image material has its own credits.

For code retain language/version, exact function, required dataset and data terms. Reading code is allowed; executing publisher notebooks, installing dependencies or fetching their market datasets is outside this pilot. An author's claimed numerical output is not an independent checker.

## Demonstrations and checks

At most two original task drafts per unit for this pilot, and one recorded repair per draft. Use independently specified hypothetical inputs, not copied published exercises or worked answers. One deterministic finance/mechanics task and one assumptions/evidence critique are suitable. Do not invent a historical forecast outcome or turn an author's strategy claim into a true/false profit label.

Verify all derived values with a separate calculation path, units and boundary checks. Options keys need current product-specific specifications; use the appropriate settlement/exercise/deliverable and state expiry versus pre-expiry. Statistical claims need the data-generating assumptions and distinction between estimator uncertainty, forecast distribution and historical sample variation.

Keep original failed output, verification evidence, accepted correction and reviewer disposition. If correct independent adjudication is unavailable, put the item in an unresolved queue, not accepted training. These are proposed preparation tasks; no accepted examples exist merely because this specification was written.

## Acceptance and output

Deliver a compact manifest of selected sections; a structured extracted lesson file; accepted/rejected/unresolved task candidates; independent calculation evidence; extraction-error counts; and an access/conditions/gap report. Source IDs and section locators must resolve back to the catalog. Do not create an apparently completed corpus by filling missing fields with model guesses.

Reject silent edition mixing, unmarked copied exercises, formula corruption, missing figure dependencies, current facts substituted into historical examples and ambiguous availability clocks. For book history examples distinguish the date described, publication date and actual availability. Contemporary education may teach a durable concept but cannot be inserted into a past evidence packet before publication.

No benchmark/eval starter prompts or answer keys enter the generation inputs. Book-derived tasks are training/development material; sealed evaluation tasks require separately owned new compositions and adjudication. Pilot output is reviewed before any bulk collection, synthetic expansion or adaptation run.

## Indicator lessons from books and public documentation

For C02 follow the family map and time contract in capability_curriculum.md. Extract formulas and assumptions, not a list of confident buy/sell slogans. For each selected indicator record source, canonical name versus platform alias, library/core/wrapper revision, inputs, parameters, smoothing/seed, warmup, missingness, units and session/price-adjustment conventions. Do not assume every function in current online docs exists in the chosen pinned release.

Preserve computation/availability/plot timestamps and provisional/final status for shifted/confirmed indicators. Test causal-prefix consistency after future observations are appended; retrospective pivots must carry the confirmation delay. Incomplete bars, future-chosen anchors and backplotted labels cannot silently enter past trade inputs. Synthetic chart prices do not establish actual executable fills. No bulk chart screenshot generation or full documentation scrape is needed for the initial lesson pilot.
