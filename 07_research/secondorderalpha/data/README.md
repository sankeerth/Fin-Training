# Independent analyst-capability data package

Confirmed user requirement: prepare one reusable capability dataset that can train a standalone analyst specialist or augment the broader financial specialist. This directory holds its preparation contract and manifest, not downloaded articles or an accepted training dataset.

The [reconstruction](../reconstruction/README.md) supplies three public development packets plus separate arithmetic keys and later observations. The483-row bounded price sample is development evidence, not an accepted general market panel. Reference those files; do not copy them into a second standalone/additive corpus or a sealed test. Their original-vintage limitations and already-public status travel with every derivative task.

## Package components

| Component | Purpose | Independence requirement |
|---|---|---|
| Foundation references | Market instruments, indicator definitions, macro releases, numerical tools and option mechanics | Explicit manifest dependencies; standalone route does not assume prior specialist training |
| Evidence episodes | As-of observations, charts where justified, events and prior theses | Stable episode/source-version IDs and availability evidence |
| Verified task records | Extraction, tool use, chart state, conditional analysis and updates | Checkable targets; unresolved judgments retained separately |
| Forecast targets | Realized outcomes linked to registered opportunities | Separate evaluator-owned outcome store; no future evidence in analyst inputs |
| Evaluation partitions | Development, validation and sealed/prospective tests | One canonical split registry across standalone and additive routes |

Use [module_manifest.json](module_manifest.json) to select those components. The manifest is a proposed contract with unfilled data references, not proof of acceptance. Shared foundations remain in their canonical project locations and are referenced by IDs/version hashes. Do not copy them into two corpora or count them twice in mixtures.

## Future storage layout

Prepare only when execution is authorized:

- `manifests/`: immutable accepted source/version, episode and split manifests, including hashes and conditions.
- `prepared/`: validated task records using the existing project post-training schema plus module metadata.
- `evaluations/`: protected evaluation manifests and evaluator-owned references. Public development examples remain clearly marked.

Large raw source objects belong in a separately configured data store, referenced by content hash; do not commit a scraped archive or large prepared dataset to this research repo by default. Raw/prepared/evaluation directories have not been populated.

## Record identity and preparation

Use the existing [post-training record template](../../../03_data/post_training_record.template.json). Module metadata should identify `module_id`, `module_version`, `task_type`, `episode_id`, `source_version_ids`, `prerequisite_ids`, `split_registry_id`, `label_provenance`, `verification_status` and `training_route_eligibility`. Eligibility can allow both routes; it is not a new copy of the record. Preserve the thesis/rule version fields defined in the training plan.

Deduplicate exact copies and related paraphrases, chart crops, syndicated stories and shared events. Assign split groups before teachers generate answers or charts are rendered. Both training paths must exclude every sealed episode and its linked variants. A record accepted into the standalone training set cannot later become a supposedly untouched test of the additive route. Use separate task labels for source-supported interpretation, numerical calculations, future outcomes and discretionary judgments.

## Foundation versus author-derived material

The author supplies task ideas and analytical examples, not the whole knowledge base or an automatic label authority. Necessary general-market foundations are part of this module's declared inputs. Qualified primary data and independent calculations supply factual/numerical supervision. Original failed, inactive, contradictory and ambiguous cases are as important as successful examples. The eventual model can produce closely comparable briefings without copying the author's prose, private indicators or unverified causal claims.

Acceptance requires source/version provenance, appropriate use conditions, timing qualification where applicable, reviewed task targets, cross-route split checks and learning-curve evidence. Mixture weights and quantities remain unresolved until diagnostics identify what needs training.

## Prepared untouched-model development job

`baseline_requests.jsonl` and `baseline_job.json` now prepare17 requests:14 paired field questions and3 episode briefings. The metadata pins the provisional Qwen3-4B/8B revisions, input/payload hashes, output budgets, proposed nonthinking mode, no-tool boundary and executor records required. **No model was called, installed or downloaded.** Reproduce with `python3 07_research/secondorderalpha/reconstruction/prepare_baseline.py` from the project root.

Send only each request's `messages` to the model, with a fresh context per request. `case_id` and `task_group` are external executor metadata; attach the immutable ID after generation for scoring. A/B case labels correlate with answers, so sending raw fixtures or the whole job object would introduce a shortcut. The prepared payload removes IDs/family metadata, shuffles order with a recorded seed and rejects leaked scoring IDs. This is a development control, not proof of no model memory or a sealed evaluation.

Keep the14 field responses and3 briefings in separate evaluation reports. Do not send answer keys, outcomes, full future prices, replay results or current web content. Preserve raw output hashes, parse failures and every missing response. Changing prompts/templates/tools creates a new run version. This package remains an unexecuted diagnostic job and has no accepted training corpus.
