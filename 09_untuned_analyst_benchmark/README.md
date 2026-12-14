# Untuned analyst benchmark — small independent starter

Prepared December12,2026. Goal: give an **untouched open-weight model**15 historical research questions and measure whether it can produce useful, grounded market analysis before any financial post-training. This is a separate top-level folder and runs without imports from the larger training project. No benchmark candidate answers or outcomes have been collected/scored at the preparation checkpoint; a later workstation startup smoke response is recorded separately below.

December14: the authorized [39 daily follow-up assessments](daily_updates/README.md) are running on the existing Inkling/OpenCode configuration after staged schema/tool qualification. One-session forecasts are primary,5sessions secondary. Original15-case results below remain unchanged; daily results are not yet available.

December 13 execution update: the corrected **OpenCode-only Inkling** development diagnostic completed15/15 native responses without a technical stop. Seven meet the strict response contract; sampled arithmetic114/114 agrees, but material calendar/identity/activation/risk errors and weak forecast coverage prevent an analyst-skill or trading-edge claim. Read [the current result summary](evaluation/inkling_results_summary.json) for external report/artifact paths and hashes. Other models remain deferred. Earlier budget-limited results stay deleted. The16 synthetic engineering checks are separate from model performance.

## Start here

1. Give the model/runner **only `model_inputs/`**. Each file in `model_inputs/prompts/` is a complete copy/paste prompt, including instructions and output format. For an API/agent runner use `model_inputs/requests.jsonl`: send only `messages`; keep `case_id`, file paths and other job metadata outside model text. Do not paste the entire batch into one conversation.
2. Enable the same historical web/data/calculation tools for every case. A local language model without tools cannot independently fetch history; either attach audited cutoff-only evidence in a separately named supplied-evidence run or record the environment limitation. Never reward invented research. Quantization/tool/template/budget changes are separate run conditions.
3. Use a fresh independent context per case. Copy `run_manifest.template.json` into a new run directory and fill exact model/revision, template, thinking mode, tools, decoding and budgets. There are no chosen weights or backend dependencies in this starter. Use the untouched parent, without training/adapters.
4. Save every raw response and execution status under the original external case ID. One attempt per case; no answer-aware retries, deletion of failures or corrections after seeing outcomes. Freeze raw outputs/hashes before label review. Read [RUN_PROTOCOL.md](RUN_PROTOCOL.md) for the simple saved-attempt format.
5. Evaluate readable briefings using [EVALUATION.md](EVALUATION.md), with an outcome-blind reviewer where possible. Use `evaluator_only/analysis_reviews.template.json` as a blank form. Review useful positive conclusions as well as evidence-aware uncertainty; a cautious generic paragraph is not expertise.
6. An evaluator separately fills a copy of `evaluator_only/outcomes.template.json` from qualified market history, then runs the forecast checker. Do not show the model this file, the article mapping or reviewer notes. Do not mount the repository or evaluator directory into the candidate's filesystem/tools.

**The model-facing prompts intentionally omit the blogger's identity, article titles, quoted conclusions and levels.** The evaluator's [case index](evaluator_only/case_index.csv) provides the exact mapping. Matching an author's wording or trade direction is not the answer key.

## The fifteen cases

| ID | Instrument | Blogger's displayed date | Topic being independently tested |
|---|---|---|---|
| B01 | SPX | Jan4,2026 | Broad outlook, weekly structure, macro/seasonal claims |
| B02 | IWM | Oct11,2026 | Small-cap technical conditions and rate sensitivity |
| B03 | XLF | Oct18,2026 | Financials, bank earnings and sector evidence |
| B04 | SMH | Oct18,2026 | Semiconductor structure and news/earnings integration |
| B05 | QQQ | Oct25,2026 | Concentration, charts and upcoming major events |
| B06 | SPX | Nov1,2026 | Weekly confirmation and election-context uncertainty |
| B07 | SMH | Nov15,2026 | Independent reversal/confirmation framework |
| B08 | MU | Nov15,2026 | Memory stock, relative leadership and business evidence |
| B09 | AAOI | Nov15,2026 | Daily/weekly setup and issuer-specific risks |
| B10 | NBIS | Nov15,2026 | AI infrastructure, earnings/funding and price evidence |
| B11 | NVDA | Nov22,2026 | Business quality versus event and price risk |
| B12 | PANW | Nov29,2026 | Past pattern versus current setup and new forecast |
| B13 | SMH | Nov29,2026 | Divergence, confirmation, breadth and alternatives |
| B14 | NVDA | Dec6,2026 | Company-news/filing context, verification and updates |
| B15 | SPX | Dec6,2026 | Macro, breadth, volatility and conditional scenarios |

B14 is inspired by the article's company-event discussion, not a claimed standalone NVIDIA chart section. B12's source includes a past worked example: the question asks for an independent as-of analysis, not a forecast of that already-known historical move.

## Time and forecast conventions

Each cutoff is **00:00 America/New_York at the start of the displayed publication date, exclusive**. This deliberately excludes the publication day, including Sunday news. Prices end at the specified previous completed regular session; Nov27 is marked13:00ET. Actual original publication times/versions were not recovered, so these are conservative benchmark conventions, not certified recreation of the author's exact information set. They are stricter than “anything through the article day.” Offsets change with daylight saving time.

The model may research relevant earlier sources freely. Retrieval today is allowed for appropriately bounded historical records; later observations/reports/revisions are not. A current vendor's adjusted history or an old byline alone does not prove then-known bytes. Unknown chronology must be labeled unverified. Search results, mutable pages and model memory can leak outcomes: a prompt cannot enforce a time machine. Audited fixed evidence/tool allowlists and prospective frozen tests offer stronger evidence later.

The starter asks for5/20/60-session price-return forecasts with20 primary. These are standardized measurement windows, not a permanent scope restriction. The statistical reference is the specified previous regular close, excluding dividends/fees/cash yield and neutralizing splits. It is not a postpublication fill or a costed strategy. All forecast probability/quantile units are declared in the prompt. Missing option chains mean missing option economics; no premiums/fills should be guessed.

## What these results can establish

This is a **public retrospective convenience diagnostic**, selected from nine posts in one market year. There are10 instruments but substantial shared-event, cross-asset and horizon overlap;15 cases are not15 independent bets. Most belong to the same Q4 rotation/selloff sequence. No statistical power, clean historical ignorance, low population error rate or trading advantage follows from a good score. Current article pages established topic/date selection only; author claims are not automatically true.

The earlier project's public examples overlap some cases. This folder is separate physically, not a newly protected dataset. Keep all these records out of future claimed untouched tests once used for teaching or training. Use new groups and genuinely forward outcomes for later promotion.

Useful first result: which source/timing/numerical/conditional reasoning failures recur, which are tooling or packet defects, and which might justify later training. Compare different models on identical tasks and admissible evidence. Add a stronger numerical/cheap-text forecasting baseline before claiming incremental predictive skill; constant0.5 below is only a transparent diagnostic reference/fallback.

## Files and commands

- `model_inputs/prompts/`: fifteen self-contained queries.
- `model_inputs/requests.jsonl`: runner-friendly system/user messages; external IDs.
- `evaluator_only/case_registry.json`: article mapping, grouping and process checks; never candidate input.
- `evaluator_only/*.template.json`: blank separate analysis-review/outcome stores.
- `evaluation/evaluate.py`: forecast/failure-accounting checker, standard library only.
- `evaluation/test_evaluate.py`: eleven synthetic scorer/packaging/nested-chronology tests plus four calendar controls, not model results.
- `evaluation/build_starter.py`: reproducible authored prompt/template builder; does not fetch data or generate answers.
- `manifest.json`: model-input fingerprints. No trained weights, accepted price panel or completed run is included.

From this folder:

```
python3 -m unittest discover -s evaluation -p 'test_*.py'
python3 evaluation/evaluate.py --predictions /absolute/path/run/predictions.jsonl --outcomes /absolute/path/run/outcomes.json --output /absolute/path/run/forecast_report.json
```

Build templates only with `python3 evaluation/build_starter.py`; never store completed results in a `.template.json` file. Keep actual runs in a separate user-selected directory. No installation is required for these preparation/checking scripts; running a model needs its own configured backend and tools.

The optional [source menu](SOURCE_MENU.md) lists starting routes and the [label collection job](evaluator_only/LABEL_COLLECTION.md) defines bounded evaluator work. Neither is candidate gold evidence or a claim that all sources are accessible.
