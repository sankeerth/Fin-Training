# Financial model research and training handoff

Updated December 7, 2026. Workspace: `/Users/sy/Documents/Fin Training`.

## Goal and current recommendation

Build an open-weight financial specialist for US stocks, ETFs, indexes and common options strategies over days to months and potentially longer. The intended system should understand evidence, calculate correctly, reason through scenarios, forecast with measurable uncertainty and contribute useful trading decisions. Historical backtests and eventual paper trading must test that contribution.

Follow the ordered roadmap: first qualify the untuned forecasting pilot and applied-finance diagnostic, then train a small verified SFT dataset only for measured correctable failures. Add more complex post-training only when an observed failure justifies it. Keep changing market facts in dated evidence retrieval, reliable calculations in tools and economic outcomes in an independently checked ledger. This is the current strategy recommendation; it has not yet been validated by training results.

The complete user requirements are in [GOALS_AND_REQUIREMENTS.md](GOALS_AND_REQUIREMENTS.md). This handoff consolidates the present state; the linked catalogs and technical documents remain the detailed evidence. No complete internet/GitHub survey or complete free Yahoo archive is claimed.

Current counts are generated in [PROJECT_STATUS.json](../07_research/PROJECT_STATUS.json).

## What is saved and what has actually run

| Asset | Current state | Authoritative local path |
|---|---|---|
| Data-source catalog | Indexed records; live count in generated status | `03_data/source_index.csv` |
| Book/edition catalog | Edition-specific records; live count in generated status | `03_data/book_index.csv` |
| Repository catalog | Scoped reuse records; live count in generated status | `07_research/repository_inventory.csv` |
| Research-method evidence | Evidence records with explicit inspection depth; live count in generated status | `07_research/post_training_evidence.csv` |
| Individual and institutional authors | Candidates with access/quality notes; live count in generated status | `03_data/individual_sources.csv` |
| Capability curriculum | 12 areas | `01_strategy/capability_curriculum.md` |
| Evaluation families | 34 designs | `04_evaluation/evaluation_case_index.csv` |
| Runnable development tasks | 28 cases: 22 original hypothetical tasks and six original source-based questions | `04_evaluation/starter/fixtures/` |
| Small source extracts | Seven manually checked BLS, Cboe, Apple and Econoday records | `04_evaluation/starter/fixtures/evidence_packets.jsonl` |
| Advanced task designs | Eight expert blueprints, nine worked explanations, four proposed task environments | `04_evaluation/` |
| Worker handoffs | Ten bounded preparation specifications | `03_data/worker_specs/` |
| Experiment hypotheses | 18 planned or conditional comparisons | `05_experiments/experiment_register.csv` |

These counts describe records and designs, not fully approved datasets or independently demonstrated skill. Scorer engineering checks have run, including known-answer controls, purposeful wrong-answer controls and 30 regression test methods across ledgers, continuous formulas and development fixtures. Small public access checks have also run, including two actual Dolt option rows, two pinned SPY expiry aggregates, same-day BLS archive payload checks and selected product-page states.

No checkpoint has been downloaded, run through this evaluation suite, fine-tuned or trained. No market backtest or paper-account connection has run. No bulk corpus, full option-history file or large news shard has been acquired. There is no accepted production training corpus or performance-selected final backbone yet. Evaluation fixtures are development assets and must not become training examples.

## Workspace map and reading order

| Folder | Responsibility |
|---|---|
| `00_project_handoff/` | This consolidated summary and user requirements |
| `01_strategy/` | Brief, curriculum, overall strategy, detailed post-training program and roadmap |
| `02_models/` | Provisional backbones, diagnostic financial checkpoints and numerical controls |
| `03_data/` | Source catalogs, selection/routing plans, source audits, record template and worker instructions |
| `04_evaluation/` | Evaluation design, forecast contracts, expert cases, development fixtures and scorers |
| `05_experiments/` | Registered comparisons and unfilled run manifest |
| `06_paper_trading/` | Later prospective evaluation plan |
| `07_research/` | Evidence registers, code findings, synthesis, decisions and continuation queue |
| `08_artifacts/` | Artifact-location guidance; no bulk training corpus is stored here |

For a fresh session, read this summary and the requirements, then [AGENTS.md](../AGENTS.md), [START_HERE.md](../07_research/START_HERE.md), [post_training_program.md](../01_strategy/post_training_program.md), [evaluation_blueprint.md](../04_evaluation/evaluation_blueprint.md) and [first_training_corpus_plan.md](../03_data/first_training_corpus_plan.md). Consult the catalogs for evidence rather than repeating discovery or treating old recommendations as proven results.

## System responsibilities

The specialist's weights should learn durable concepts, evidence discipline, tool selection, conditional analysis, structured forecasts, strategy comparisons and error recovery. An as-of evidence store supplies changing facts such as releases, filings, announcements, contract information and corrections. Numerical tools calculate indicators, payoffs, Greeks, accounting and forecast baselines. A replay or forward ledger records positions, cash flows, actions, outcomes and costs.

This separation supports the trading objective: it makes errors attributable and keeps tomorrow's facts out of static-weight promises. It also allows comparisons of the language model alone, numerical tools alone and their combination. The eventual specialist can still be conversational; its calculations and evidence should remain auditable.

## Model choice and comparison plan

[Qwen/Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B) is the provisional reproducible control. It is an existing post-trained checkpoint before our adaptation, not a foundation model trained from scratch. Before the first training run, compare it with the smaller same-family [Qwen3-4B](https://huggingface.co/Qwen/Qwen3-4B) under the same reviewed finance tasks, tools and inference budgets. [Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B) is optional when it could change selection. Freeze one backbone for the first specialization experiment. This prevents source, optimizer and model changes from becoming one uninterpretable result.

Later comparisons include Google Gemma 4 E4B IT for an independent family and Qwen3.8-27B for greater capacity. Their cards were inspected, but architecture-specific training support and actual hardware feasibility remain open. Effective parameter counts, total weights and memory requirements are different quantities. The user's separate GPU desktops are not one pooled-memory machine.

Financial diagnostic checkpoints include Salesforce Llama-Fin-8b and TheFinAI Fin-o1-8B. The latter's Qwen3 base makes a same-base comparison informative, but access conditions and training/evaluation overlap need qualification. Fin-o1-8B and the similarly named earlier Fino1-8B are different artifacts. No gated access form was submitted.

Numerical forecast controls start with base rates, random walks, simple momentum, trailing volatility/EWMA and a tabular model. Optional pretrained tools include Chronos-2, TimesFM 2.5, Moirai 2.0 and FinCast, subject to artifact and overlap checks. None has run. A marginal quantile forecast is not a joint price path or a ready-made barrier/option-profit probability.

The model-selection record is [02_models/model_selection.md](../02_models/model_selection.md). Exact revisions, tokenizer/chat template, thinking mode, precision, tool schema and budgets must be frozen before execution.

## The full training sequence

### Establish contracts and protected evaluations

Define the task, decision time, instrument, horizon, evidence availability, output fields, allowed tools and independently checked answers. Separate development, validation and protected promotion sets by source document, event and template family. Numerical variants of one template are not independent tests. Historical model memory remains possible even when our own data is split chronologically, so prospective forecasts are essential later.

### Measure the strongest fair baseline

Compare the existing checkpoint without tools and with a fixed set of tools. Include numerical and simple-rule controls. Measure mechanics, source grounding, interpretation, uncertainty, structured output and workflow recovery separately. More reasoning tokens, retries or an ensemble are separate inference-budget conditions, not free improvements attributed to training.

No baseline run is complete. Its failure report should determine the first data allocation and whether the provisional backbone remains appropriate.

### Build verified demonstrations and run the first SFT experiment

Use source-backed extraction, independently solved mechanics, conditional reasoning, tool trajectories, strategy comparisons and explicit missing-evidence cases. A teacher drafts candidates; independent checks and reviewers determine acceptance. Do not provide future market outcomes to a teacher and then present its explanation as contemporaneous reasoning.

The proposed first preparation pilot has 24 finance tasks: four each for mechanics, extraction, interpretation, tools, strategy reasoning and probabilistic reporting. Two general-skill conversations are separate serialization controls. Begin with one draft per task and at most one recorded repair. Return accepted, rejected and needs-adjudication records, including failure denominators. The pilot has not executed.

The provisional 1,000-example allocation is 200 mechanics, 150 macro/company extraction, 150 interpretation, 150 tools/retrieval, 150 strategy/management, 100 probability reporting and 100 general regression anchors. Learning-curve proposals are 250, 1,000 and 4,000 accepted examples. These are experiment budgets to revise after the pilot and baseline, not sufficient-data claims or acquired datasets.

Use a qualified adapter/quantization recipe initially, with native message serialization and correct assistant/tool loss masks. Audit truncation and representative token labels before training. Hardware settings are deferred.

### Correct measured recurring failures

Compare corrected SFT, evidence/retrieval repair, checked candidate selection and, when justified, preference optimization such as DPO. Preference pairs require identical evidence and a material quality difference. Retain ties and both-bad cases outside forced pairs. Do not reward verbosity, automatic agreement, excessive confidence or automatic no-trade answers.

Current-model failures can guide training acquisition, but protected test failures cannot become the training pool. Retain a random audit slice to catch confidently wrong cases and measure selection bias.

### Add verifiable rewards only after the checker is qualified

Possible tasks include numerical payoffs, units, time boundaries, tool arguments and deterministic end states. Independently audit both reference answers and checker equivalence. Inspect the exact trainer's loss reduction, advantage normalization, clipping, reference behavior, masks and truncation. A GRPO label does not uniquely specify the objective.

Format, length and tool-count incentives cannot compensate for wrong finance. Monitor independent accuracy and critical errors beside reward. This stage is conditional, not a prerequisite to the first useful model.

### Train and evaluate forecasting as its own objective

Define binary events and continuous return/volatility targets precisely, with target maturity, pricing convention and horizon. Compare a numerical baseline, LLM-extracted event features feeding that baseline, direct language-model forecasts and a calibrated hybrid. Fit calibration and ensemble weights only on allowed training/validation data.

Use proper scoring rules, including Brier/log loss and quantile/interval scores. Keep missing outputs and pending outcomes visible. A single realized outcome is not the event's true probability. Rewarding whichever forecast was most confident about the eventual winner is not a valid calibration objective.

Before outcome-based RL, audit whether the actual advantage transformation preserves the intended probability incentives. The saved contract contains an original example showing how reducing score differences to their signs can discard useful probability-distance information.

Correctness confidence is a separate optional experiment: confidence in a particular financial answer is not the probability that a stock rises or an option profits. Compare prompted self-evaluation, a simple calibrator and graded-answer adaptation only if useful. Accuracy and error-versus-coverage must accompany calibration.

### Consider domain adaptation and advanced teacher methods conditionally

Continued pretraining is justified only if broad domain comprehension remains weak after targeted SFT/retrieval. Compare sequential adaptation and joint domain-text/instruction replay under controlled budgets. Preserve general numerical, instruction and tool capabilities.

Other optional comparisons are retention regularization against the frozen starting checkpoint, student-generated trajectories with teacher feedback, task batching, specialist teacher routing and context compaction. Stored teacher demonstrations, frozen-base retention and on-policy teacher token feedback are different methods. Start with one qualified teacher; token-level distillation requires access/alignment beyond text-only answers.

For compaction, preserve the exact per-turn context that produced each action. A later regenerated summary cannot silently substitute for that context during policy scoring. No compaction trainer or full trading-return RL system is selected.

### Qualify replay and then forward paper testing

First verify cash/share/contract transitions with an independent ledger. Then assess whether the specialist adds net value beyond simple rules under matched costs, constraints and information. Options need real contract observations, spreads, lifecycle rules, expiry/settlement, assignment and daily valuation; underlying returns are not option P&L.

Freeze the model, adapter, tools, prompts and strategy before forward paper evaluation. Log all eligible forecasts and decisions, including no-trade and unresolved long-horizon targets. Brokerage and account decisions remain deferred. A few wins or losses must not trigger automatic online fine-tuning.

The operational recipe is [post_training_program.md](../01_strategy/post_training_program.md); all 18 comparisons are in [experiment_register.csv](../05_experiments/experiment_register.csv).

## How published company and research methods inform this plan

| Evidence family | Useful transfer to this project |
|---|---|
| OpenAI InstructGPT; Meta Llama 3 | Verified demonstrations, reviewed feedback and repeated data-improvement loops |
| Anthropic Constitutional AI and confidence/reasoning studies | Explicit critique criteria, separate answer/confidence checks and evidence-based evaluation of explanations |
| DeepSeek-R1 and Qwen reasoning recipes | Qualified teacher transfer and checkable rewards, adapted to the actual small-model gap |
| AllenAI Tulu/Olmo and public instruction mixtures | Capability-oriented data selection, decontamination and retention controls |
| NVIDIA Nemotron, OpenThoughts and Microsoft Phi reasoning work | Candidate selection, artifact audits and difficulty/learnability comparisons |
| Salesforce FinDAP | Conditional financial domain adaptation with instruction replay and controlled objective comparisons |
| Thinking Machines and the public Bridgewater case | Expert financial document judgments, disagreement review, task batching and optional on-policy feedback |
| Financial forecasting and trading-agent research | Proper scores, opportunity-selection controls, exact context preservation and separately qualified economic claims |

These are published methods and hypotheses, not access to private internal recipes. The [75-record evidence register](../07_research/post_training_evidence.csv) records what was actually inspected and the limits on transfer.

## Training data selection and exact locations

No final accepted training dataset exists yet. The working selection is a set of priority bundles and audit candidates. Source IDs below resolve to complete entries in [source_index.csv](../03_data/source_index.csv). External addresses identify candidate inputs; local planning paths identify instructions, not downloaded payloads.

### Official evidence and concepts

| Source and IDs | Location | Intended learning |
|---|---|---|
| SEC filings and XBRL, S004/S055 | `https://www.sec.gov/search-filings/edgar-application-programming-interfaces`; `https://www.sec.gov/dera/data/financial-statement-data-sets.html` | Values, fiscal periods, comparisons, guidance and amendments |
| Issuer investor relations, S023 | Per-issuer original releases; discover through filings | Earnings and corporate-event extraction; original attribution |
| BLS, S007 | `https://www.bls.gov/data/`; release archive URLs in the catalog | Inflation, jobs, units, first prints and revisions |
| BEA, S008 | `https://www.bea.gov/news/archive` | PCE, income and GDP release interpretation |
| ALFRED, S005 | `https://fred.stlouisfed.org/docs/api/fred/alfred.html` | Observation vintages and revisions |
| FOMC/testimony, S009/S093 | `https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm`; testimony archive | Statements, minutes, projections and distinct public-release times |
| OIC, Cboe education and OCC, S013/S014/S039/S109 | `https://www.optionseducation.org/`; `https://www.cboe.com/optionsinstitute/learningportal`; `https://infomemo.theocc.com/infomemo/search` | Options concepts and exact contract events |
| MIT/Yale/NYU, S040/S117/S118 | Official course pages listed in the source index | Selected concepts, exercises, explanations and assumption-sensitive reasoning |

Preparation contracts: [01_official_filings.md](../03_data/worker_specs/01_official_filings.md), [02_macro_releases_and_vintages.md](../03_data/worker_specs/02_macro_releases_and_vintages.md) and [05_authors_and_video.md](../03_data/worker_specs/05_authors_and_video.md).

Additional macro sources include Philadelphia Fed SPF, Cleveland nowcasts, GDPNow, FRED-MD/QD, Econoday partner previews, SF Fed Economic Letter, NY Fed Liberty Street Economics, NY Fed surveys and USMPD. Their roles differ: surveys, numerical forecasts, later-published responses, post-event reactions and explanatory research cannot be merged into one generic contemporaneous consensus field. FRASER provides a concrete older-document route, with issue-level coverage/OCR qualification still pending.

### Yahoo and other news or transcript candidates

| Candidate | Exact location or file lead | Current decision |
|---|---|---|
| FelixDrinkall financial-news-dataset, S044 | `https://github.com/FelixDrinkall/financial-news-dataset`; yearly compressed files 2017–2023 listed at `https://huggingface.co/datasets/luckycat37/financial-news-dataset/tree/main` | Priority small audit; separate future-price fields from article inputs |
| Defeat Beta, S137 | `https://huggingface.co/datasets/defeatbeta/yahoo-finance-data`; `data/US/stock_news.parquet`; US transcript artifact under `data/US/`, with its exact filename resolved from pinned `spec.json` and file listing | Priority metadata-first news/transcript audit; no Parquet read yet |
| CCFinance, S079 | `https://huggingface.co/datasets/marcusinthesky/CCFinance` | Audit metadata/text links and availability before use |
| Common Crawl, S047 | `https://commoncrawl.org/cdxj-index`; capture records identify WARC filename/offset/length | Targeted inventory and selected captures only; no complete Yahoo coverage established |
| edaschau financial_news, S045 | `https://huggingface.co/datasets/edaschau/financial_news` | Optional; visible date/relevance problems need qualification |
| FNSPID, S046 | `https://github.com/Zdong104/FNSPID_Financial_News_Dataset` | Conditional; source conditions, timestamp processing and future labels need audit |
| Reuters via NIST, S135 | `https://trec.nist.gov/data/reuters/reuters.html` | Optional research-request route for specific windows; no request sent |
| CNBC press room, S035 | `https://pressroom.versantmedia.com/cnbc/press-releases` | Selected public interview text before video transcription |
| Institution-hosted FT excerpt, S156 | St Louis Fed Musalem June 6, 2025 PDF URL in the catalog | Representative conditional-analysis passage; edited excerpt and publication timing retained |
| Earnings-21/22, S153 | `https://github.com/revdotcom/speech-datasets`; `earnings21/earnings21-file-metadata.csv`; dataset transcript directories | Small annotated-text pilot; no audio/LFS download |
| ConEC, S157 | `https://github.com/huangruizhe/ConEC` | Optional correction/context audit; ASR bias lists are not complete financial evidence |
| TV captions, S154/S155 | `https://archive.org/details/tv`; `https://github.com/notnews/archive_news_cc`; Dataverse DOI `10.7910/DVN/OAJJHI` | Optional station/date qualification; actual deposit/item access remains unresolved |

The published Defeat Beta spec and pinned file listing are the routing authority for the transcript filename. Dataset update times are not article publication times. Compressed files and Parquet LIMIT queries can still move substantial bytes, so later workers must enforce actual byte/time budgets.

The archive plan is [free_archive_access_plan.md](../03_data/free_archive_access_plan.md); extraction instructions are [03_yahoo_and_common_crawl.md](../03_data/worker_specs/03_yahoo_and_common_crawl.md) and [06_existing_corpora.md](../03_data/worker_specs/06_existing_corpora.md). Useful partial collections exist; a complete, freely usable, decades-long Yahoo full-text archive has not been established.

### Price history and options observations

OptionsDX S058 is the first downloadable EOD-chain pilot candidate. Browser states showed zero prices for selected SPY and SPX 2010/2023 variants. This does not establish every intervening variant, actual file completeness or long-expiry breadth. The correct SPX product lead is `https://www.optionsdx.com/product/spx-option-chain/`. No checkout or file acquisition occurred.

Dolt S059 is at `https://www.dolthub.com/repositories/post-no-preference/options`, with observed `option_chain` and `volatility_history` tables. Two A option rows and a small expiry aggregate were read. A Saturday snapshot date, absent quote-time/lifecycle fields and unverified long-DTE coverage limit replay use. No broad database export occurred.

QuantConnect/AlgoSeek S158/S159 list free equity/index option data access within the hosted platform, with separate paid local downloads. This is a possible independent replay route, not an established free local training-data entitlement. No account or run exists. Alpaca S160 is a recent-data candidate; its free indicative feed must remain distinct from actual OPRA observations.

Free equity-history and lifecycle candidates include Stooq, legacy WIKI, Nasdaq directory snapshots, US Markets TimeMachine, selected community panels, pitindex, Stock-Data and filing-based delisting discovery. No broad free survivorship-safe total-return panel has passed qualification. OpenSourceAP S147 offers released factors/portfolio returns as optional controls; its raw reconstruction has separate input dependencies. Paid CRSP, Sharadar, OptionMetrics, Norgate and other feeds remain gap comparisons rather than purchase decisions.

Instructions: [08_equity_history.md](../03_data/worker_specs/08_equity_history.md) and [04_options_history.md](../03_data/worker_specs/04_options_history.md). Require stable identities, action conventions, raw versus adjusted bases, actual expiries, deliverables, bid/ask and temporal provenance. Unknown terminal values must not be replaced with invented realized losses.

### Existing demonstrations and general retention data

NVIDIA S123, `nvidia/Nemotron-SFT-Agentic-Finance-v1`, is a priority tiny audit of released SEC-grounded multi-turn demonstrations. S124, `nvidia/Nemotron-RL-Finance-Tool-Calling-v1`, is conditional on reconstructing the correct environment/evidence and checker boundaries. Their reported dataset sizes are not accepted-example counts for this project.

Optional general anchors are S095 `nvidia/Llama-Nemotron-Post-Training-Dataset`, S096 `open-thoughts/OpenThoughts3-1.2M`, S097 `allenai/Dolci-Instruct-SFT` and S098 `Salesforce/APIGen-MT-5k`. Select relevant small slices only after provenance, role formatting and benchmark-overlap checks. Existing financial QA/CoT mixtures are also candidates, not wholesale defaults.

The source-to-task and labeling rules are in [data_design.md](../03_data/data_design.md). An unfilled candidate schema is [post_training_record.template.json](../03_data/post_training_record.template.json); it is not training data. Worker instructions are [07_post_training_data.md](../03_data/worker_specs/07_post_training_data.md).

### Expert authors and subscriptions

The roster includes Kobeissi, Kris Abdelmessih/Moontower, Robert Carver, Adam Grimes, Bill McBride/Calculated Risk, Ernest Chan, Euan Sinclair, tastylive educators, Damodaran, AQR, Alpha Architect, Robot Wealth, QuantStart, Newfound/Corey Hoffstein and other selected viewpoints. Priority is original public writing/slides/transcripts; paid subscriptions are not yet recommended.

Teach verifiable concepts, attributed interpretations and research discipline rather than an individual's style or a policy of copying famous forecasts. Preserve opposing views and failed calls. X API training is excluded from the default route under the terms inspected; separately hosted author material needs its own qualification. Prefer official/publisher transcripts before new YouTube transcription. The full roster and passage audits are in [individual_sources.csv](../03_data/individual_sources.csv) and [author_lesson_audits.md](../03_data/author_lesson_audits.md).

## Data preparation and labeling contract

Keep four products separate: immutable source evidence, verified demonstrations, future outcomes and evaluation packets. Store document/version IDs, URLs, publication/availability/capture times, units, content hashes, correction status, source/event/template ownership and transformations. A current scrape of an old article does not automatically prove its original wording was known on its stated publication date.

Use deterministic code for arithmetic, typed extraction checks, timestamp rules, payoff grids and outcome construction. Use reviewers for interpretation, acceptable alternative actions and contested judgments. Teacher-generated text remains a candidate. Preference labels require more care than a mechanical calculation. Optional domain-text adaptation does not require buy/sell labels.

Workers must preserve missing values, rejected records and unresolved cases rather than inventing consensus, timestamps, open interest or probabilities. Deduplicate stories, event episodes, documents and templates before splitting. Future outcomes belong in separate label stores and must not appear in contemporaneous teacher inputs. No actual bulk-storage root has been selected; the current local files are plans and small eval artifacts, not payload paths.

## Evaluation and backtesting plan

The public development cases (current count in generated status) cover defined indicators, stock splits, option payoffs, Greek units, macro surprises, release vintages, missing chains, pricing-probability distinctions, adjusted deliverables, index settlement, pre-expiry spread P&L, issuer fiscal-period extraction and cash/successor-share accounting. Source cases use small curated extracts with explicit limitations. Their hashes identify the project's extracted records, not preserved original web pages.

The eight expert blueprints cover correct direction with losing options; macro disinflation versus growth risk; assignment/dividends; index settlement/tradability; adjusted deliverables; surface/horizon/strategy comparisons; multi-position exposure; and belief updates versus user pressure. Four proposed environments extend these into release interpretation, options construction, position management and forecast reporting. The stateful environments are designs, not implemented simulators.

The runnable structured scorer is `04_evaluation/starter/score.py`; inputs are `fixtures/prompts.jsonl`, with answers stored separately in `fixtures/answer_keys.jsonl`. `forecast_metrics.py` provides binary diagnostics. `continuous_forecast_metrics.py` provides quantile/pinball/WIS diagnostics, with tests in `test_continuous_forecast_metrics.py`. Known-answer engineering passes are not model scores.

Next evaluation work is independent expert adjudication, valid alternatives and severity rules, protected promotion ownership, more original cases and a registered baseline. The former five-per-family/170-case proposal is retired; select original diagnostic groups around actual capabilities and determine promotion sample sizes separately. Forecast intervals need dependence-aware uncertainty; a pinned external WIS fixture now agrees, while an external runtime cross-check remains pending. Market replay needs independently validated fills and lifecycle ledgers.

Economic comparisons must retain every attempted variant and the full eligible opportunity set, not only large moves or winning forecasts. Include costs, delayed decisions, missing/stale quotes, corporate actions, delistings, contracts and portfolio exposures. DSR/PBO/SPA are qualified later statistical diagnostics with assumptions, not executed proof of edge. Prospective testing remains necessary because historical events can be present in foundation-model training.

## Repository decisions and findings that affect implementation

Use [repository_inventory.csv](../07_research/repository_inventory.csv) and [code_review_findings.md](../07_research/repository_reviews/code_review_findings.md) for exact scope and paths. The principal decisions are:

- Adapt FinGPT/FinDAP/Fin-R1/Fino1 and other finance work as references, after correcting task-specific provenance, labels and temporal assumptions. FinGPT's inspected forecast teacher sees future-return information, so its rationale recipe is not our default.
- Qualify a minimal PEFT/TRL or established trainer path rather than adopting a financial research repository's complete stack. Pin code and actual loss/mask behavior.
- Qualify LEAN/Qlib and lighter engines through independent accounting. Options screening tools and payoff libraries do not by themselves establish valid lifecycle replay.
- Keep public finance benchmarks as external diagnostics. Selected FinChain, FinanceReasoning and QF-Bench grading paths have concrete parser/checker limitations in the review; their score cannot be accepted as our oracle.
- Enforce availability in every tool, including direct HTML fetches, guessed URLs, cache hits and retries. The inspected NeMo finance environment has paths/defaults that need explicit hardening for our dated tasks.
- Verify adjustment and indicator conventions. Inspected yfinance helpers can produce different OHLC bases and replace missing volume; TA-Lib behavior is version-sensitive in selected edge cases.
- Historical membership is not historical metadata. pitindex's selected runtime attaches current enrichment, and community terminal-return helpers can apply assumed losses. These require separate handling before training labels or replay.
- Separate observed quote feeds from derived feeds and capture clocks from event clocks. The narrow XSP collector is not a months-long options corpus and does not preserve all provider timing.
- Preserve per-turn context and full-opportunity controls when transferring trading-agent research ideas. Class/format/tool rewards and custom directional scores do not establish calibrated forecasts or net option returns.

No entire repository has been certified. Many reads used moving branches; exact immutable pins and qualified pilot execution remain necessary.

## Blockers and unresolved decisions

| Blocker or gap | What it affects | Next resolving action |
|---|---|---|
| No independent adjudicated promotion set or candidate baseline | Any claim that specialization improves expertise | Review task keys/rubrics, assign protected ownership and run a frozen fair baseline later |
| No accepted training corpus or qualified teacher/checker interface | First SFT and all later optimization | Execute the bounded 24-task preparation audit after selecting training-owned inputs |
| Final backbone not performance-selected | Reproducible first adaptation | Compare provisional Qwen candidates on the same reviewed tasks |
| Complete free Yahoo decades-long archive unestablished | Broad historical news ambitions | Qualify the concrete partial-file routes and measured year/source coverage; continue bounded archive discovery |
| Free historical equities lack validated lifecycle/total returns | Broad survivorship-safe backtests | Run the lifecycle basket and source-convention pilot; preserve unresolved outcomes |
| Options files and long maturities not independently validated | Realistic options training and replay | Qualify selected EOD files, exact contracts and quotes; separately assess hosted replay access |
| Historical pre-release consensus/version coverage incomplete | Macro/earnings surprise replay | Audit public previews against preserved versions; retain missingness rather than guessed expectations |
| Source clocks, revisions and feed semantics vary | Dated evidence and economic labels | Enforce source/version-specific available-at fields and test tool boundaries |
| Public/gated artifacts have varied access and source conditions | Specific corpus/checkpoint adoption | Resolve only the relevant artifact conditions; continue other free work in parallel |
| Some archive/API routes timed out or required JavaScript/verification | Feasibility evidence, not source absence | Use bounded permitted metadata routes or alternatives; no bypass or unlimited retry loops |
| Statistical and engine layers are not executed | Claims of forecast skill or economic value | Qualified reference scores, dependence design, independent ledger and registered comparisons |
| Hardware and brokerage details intentionally deferred | Actual training and paper deployment | Resolve when entering those execution phases, without blocking current strategy work |

These do not prevent curriculum, source indexing, original evaluation design or worker-spec refinement. They do prevent claiming that a trained profitable specialist already exists.

## Immediate next steps

1. Reconcile the latest discoveries into the compact readiness/tracker views, keeping the detailed source and code records authoritative.
2. Independently adjudicate the advanced task designs and development keys; define critical failures, valid alternatives and protected promotion ownership.
3. Select training-owned evidence/templates for the 24-task preparation pilot. Keep every visible development fixture and related variant outside the accepted training pool.
4. Qualify one small official-company bundle, one macro/vintage bundle and an options/mechanics bundle. Audit a few released finance demonstrations before generating replacements.
5. Prepare the fair untouched-model comparison and numerical/tool controls. Do not execute downloads or training merely because this handoff describes them.
6. Use baseline failure categories to revise the initial mixture, then run the smallest verified SFT experiment when execution is authorized.
7. Continue targeted news-archive, equity-lifecycle, long-expiry, consensus and author-source research alongside eval development. Prioritize discoveries that close an actual capability gap.
8. Promote conditional preference/reward/domain-adaptation branches only after their gates. Qualify historical replay and eventually a frozen paper-money experiment.

## Resume and maintenance rules

The user wants the main assistant to remain the strategy brain and conserve effort on bulk tasks. Continue independent authorized research across checkpoints, send concise updates and save findings. Do not promise hidden background work, exhaustive internet coverage or uninterrupted runtime. Do not ask again for account balance or hardware details during the current strategy phase.

When updating this handoff, refresh counts from actual CSV/JSONL files, distinguish proposals from executed results, preserve the user requirements and link new evidence. Do not overwrite historical queue entries merely to make old counts look current. Update [START_HERE.md](../07_research/START_HERE.md), [research_tracker.csv](../07_research/research_tracker.csv) and the relevant canonical topic file so a new session can resume without reconstructing the conversation.

## Resumed research: books, archive access and evaluation

The user resumed broad research and added reputable finance/trading books with free access routes. The [66-title/edition catalog](../03_data/book_index.csv), [curriculum/access plan](../03_data/books_and_curriculum.md) and [worker 09](../03_data/worker_specs/09_books_and_reference_texts.md) separate complete author/official texts, HTML, companion code, publisher excerpts and unresolved access. Core free references include finance, probability, statistical learning, forecasting, portfolio theory and official options/Fed material. Danielsson adds a substantial risk-forecasting companion. Paid classics remain reference candidates; no purchase is recommended. OpenStax 2e's exact PDF endpoint now returns 200 after discovery through its official public catalog API; it is distinct from the older failed first-edition route. No book PDF was downloaded.

Books strengthen durable concepts and original verified SFT, while the existing baseline-first strategy and seed budget remain. Published exercises/variants cannot demonstrate sealed generalization. A conditional net-Greeks worked example shows state-dependent vega/theta. C02 now has explicit formula/parameter and computation/availability/plot-time requirements. D018/V34 tests delayed chart information. At that earlier checkpoint, development suite0.2 had24 cases; its known-answer and negative controls were engineering checks. Current suite/counts and verification are linked from START_HERE; no model inference ran. Adjudication now specifies author, verifier, blinded review, valid alternatives and protected promotion ownership. P078 is an optional joint VaR/ES scoring lead, not an implemented reward; binary/quantile scoring remains first.

Archive access has advanced beyond the earlier failure-only state:

- [Common Crawl evidence](../07_research/access_probes/yahoo_common_crawl_2026-12-05.json): real legacy 2013 CDX rows and one 68,843-byte HTTP 206 WARC retrieval. The record is explicitly truncated and captured about ten months after claimed publication; no accepted article or broad coverage established.
- [Defeat Beta evidence](../07_research/access_probes/defeatbeta_metadata_2026-12-06.json): pinned README/spec/file listing and independently matched news-footer metadata hash at `9e98361720843930674ae88f12f226c332862c31`. No data rows were fetched. News is about 1.61 GB and calls 2.31 GB; row-group inspection and byte ceilings precede any selective row pilot.
- [Wayback evidence](../07_research/access_probes/yahoo_wayback_2026-12-06.json): exact 2000 Yahoo Finance homepage, legacy Business Wire section and one company-article replay. Observed older hosts include biz.yahoo.com and fnews.yahoo.com. A broad prefix timed out, while exact requests worked. No complete year/publisher archive, original release clock or accepted training corpus established.

Selected companion code received real immutable scoped review. Palomar's example stock builder selects on full-period missingness and has an unresolved upstream-source mismatch. Jansen main is third-edition code; the second edition has its own branch. A public equity sample is distinct from licensed option inputs. Selected HTM implementation assumes prior-quote buybacks, cash-intrinsic expiry and premium-normalized cohort returns. Those disclosed research conventions cannot silently become actual fills, complete physical delivery or funded account ROI. A news KG derivative has a visible geographic-dateline-to-bank linking error; generated entities/themes remain claims to verify, not expert gold. An older FinBERT Yahoo corpus claim has no established reusable full-corpus route.

At the earlier book-research checkpoint, counts were 246 sources, 114 repositories, 78 methods records, 25 author candidates and 66 book/edition records, with nine worker specifications. Source/example data remain candidates; no inference, training or economic replay has run. That paragraph describes the earlier book-research checkpoint. For present state use START_HERE and generated status; the single root ZIP now identifies its newer committed snapshot in SNAPSHOT_INFO.json.

The later historical-company pass adds public annual-report PDFs, a small Columbia/Internet Archive scan/OCR collection, separate NARA record systems and library guides (S234–S239). These have source-specific access and count units, not complete market coverage. Berkshire/Oaktree remain selected financial-concept references; the 1977 Berkshire letter is signed in 1978. The latest book set also includes broader statement-analysis/efficiency classics as secondary references, preserving the swing/options focus.

Chronos-3 (S233) now has pinned public official cards and metadata. It is an optional numerical challenger under E006/E009, with a published January 2025 cutoff claim and separate text-steering/aggregate-output qualification. No service, weights or inference were executed. General time-series benchmark claims do not establish financial accuracy or trading value.


## Review-driven execution order — December 6, 2026

The [ordered runbook](../01_strategy/roadmap.md) supersedes earlier stage ordering and convenience quotas. Current counts come from [generated status](../07_research/PROJECT_STATUS.json). Start with an untuned A/B/C forecast comparison and an original applied-knowledge diagnostic; train verified SFT only against a measured correctable failure. Optional advanced training branches are parked. The first ETF/macro pilot is a bounded experiment, not a reduction of the long-term market/options/horizon scope.

The binary/quantile scorers now require evaluator-owned opportunity and outcome stores plus prediction-only submissions. The old combined input is deliberately unsupported. Omission cannot shrink the test population; pending status comes from evaluator maturity rules. Reports distinguish row/session/event weighting, standalone valid-only scores, coverage and model-plus-baseline-fallback scores. A paired moving-block comparison is exploratory, with development-derived statistical settings still pending. The 28-case public starter removes curator verdicts, fixes family/time comparison issues and adds four source-sufficient controls. Engineering regression checks pass; the current count and hashes are in starter/results/engineering_verification.json. None is a model, safety, reasoning or economic result.

Source-catalog status/disposition columns now use controlled vocabularies; original nuanced notes remain in detail columns. Worker 10 specifies article-version availability and a separately owned outcome ledger. Model cards were pinned again: the inspected Qwen cards did not disclose an explicit cutoff line, leaving historical exposure unresolved. No expert adjudicators, accepted market pilot, measured model fit, teacher selection or corrective corpus are claimed complete. See REVIEW_GUIDE for item-level dispositions and blockers.


## Analyst-capability execution — December11

The [SecondOrderAlpha module](../07_research/secondorderalpha/README.md) is independently packaged for both standalone adaptation and addition to the broader specialist. Sixteen posts/four chart images inform the method study; no complete archive or author edge is established. Three reconstructed public contexts verify standard SMA/RSI inputs while preserving custom-script and confirmation ambiguity. The module training plan now includes the operational curriculum, source-specific preparation, paired diagnostics, expert-briefing claim review and separate forecasting/economic gates.

The bounded causal engineering replay uses483 SMH bars and483 SPY bars on matching sessions, with one unchanged declared5/5-pivot/RSI14 rule and283 evaluation sessions per asset. SMH has3 qualifying setups,1 cancelled,1 pending and1 completed losing trade (−5.9053% before costs); SPY has1 qualifying setup cancelled before entry and0 trades. The assets are correlated and share an unqualified upstream source; one trade cannot support an edge claim. No profitable parameter or asset was selected. Seventeen local engineering methods and30 core evaluator methods pass separately. Fourteen public paired questions reuse the existing scorer; exact-key and degenerate controls are engineering evidence, not model outputs. The three richer reconstructed packets remain public development material.

A separate later revision supplies4 subsequent R3 sessions, preserving the original sample and incomplete5-session target. Ramp/FRED source qualification includes two actual ALFRED dated CSV snapshots showing revised October and subsequently available November data. The source-clock and original-version limits remain explicit. No model inference, SFT, accepted training corpus, protected expert evaluation or calibrated forecasting result has run. Read [START_HERE](../07_research/START_HERE.md) for current priorities and [reconstruction](../07_research/secondorderalpha/reconstruction/README.md) for files, commands and exact limitations.


December11 pre-desktop continuation: hardware/custom-model setup is pending, while source qualification, original analyst episodes, protected evaluation design and CPU-level data checks can proceed. The [roadmap queue](../01_strategy/roadmap.md#pre-desktop-work-queue--december11-user-request) defines completion evidence and dependencies. The [US history plan](../03_data/us_equity_history_plan.md) separates index closes, ETF prices/actions, historical constituents and all-Nasdaq listing histories. Tiny Nasdaq1971/1986 CSVs were retrieved; FRED SP500 remains rolling-ten-year and a1987 request returned2016+ dates. Four pinned membership repositories were inspected with two primary-event matches and a historical-cutoff bug documented. No full historical panel or model result was accepted; bulk preparation remains deferred.


December12 analyst-module review implementation: all F01–F10 accepted, no challenges. See [itemized response](../07_research/secondorderalpha/review/RESPONSE.md). Fail-closed prompt schemas, imported dependency fingerprints, R3 prior evidence/as-of keys, bounded calendar/types, denominator-preserving adapter execution and deterministic episode derivations are implemented. Eight original broader integration prototypes and a25-record shared development split registry were added without model calls; protected custody, historical source acceptance, actual parent diagnosis and conditional SFT remain open. Original vulnerable audit evidence is preserved separately; mechanical results unchanged.
