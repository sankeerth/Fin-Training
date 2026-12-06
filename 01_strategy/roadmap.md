# Research and training roadmap

| Phase | Deliverable | Evidence required to proceed |
|---|---|---|
| 1 Scope and task design | Capability map, horizon taxonomy, task schemas, source priorities | Tasks and success criteria are concrete enough to score |
| 2 Evaluation design | Audited expertise cases, numerical checks, temporal replay design | Timing rules and split ownership defined before training data selection |
| 3 Source qualification | Shortlisted providers and rights matrix | Coverage, timestamps, revisions, training rights and costs checked |
| 4 Small pilot data | A compact audited set with provenance | Labels are consistent and detectable leakage resolved |
| 5 Untuned baseline | Model plus identical retrieval and calculation tools | Reproducible task scores and failure categories |
| 6 First SFT adapter | Training manifest and before/after report | Improvement beyond noise without critical regressions |
| 7 Targeted comparisons | Conditional CPT/instruction mixtures, corrections/preferences/rewards, second checkpoint as justified | Improvements survive held-out tasks and time periods |
| 8 Historical replay | Frozen strategy variants, costs and uncertainty analysis | Results robust to reasonable assumptions and simple baselines |
| 9 Prospective paper trading | Timestamped immutable decisions and fills | Sufficient independent decisions across regimes, not a short winning streak |

Execution infrastructure, dataset downloads, mass labeling, and paper account setup are later tasks. The curriculum, evaluation blueprint, 33 evaluation families, 23 runnable development cases, eight advanced case blueprints and eight worked synthetic explanations now exist. Next evidence gate: qualify a small source subset, finalize answer keys and lock evaluation/data boundaries before choosing training quantities or hyperparameters.

## Expanded research before training execution

Follow [the research charter](../07_research/research_charter.md). Capability/evaluation design and broad discovery should inform each other. Add explicit gates for repository reuse decisions, publisher/social archive feasibility, and source-specific worker specifications before scaling data preparation. The initial model and source choices are provisional until this survey is synthesized.
