# Research synthesis and revised plan

## Active execution order after review

The [ordered roadmap](../01_strategy/roadmap.md) supersedes the historical experiment sequence below. Active specifications are E001 plus untuned E009: repair the evaluator, qualify dated sources/ledgers, compare A numerical / B cheap text / C frozen LLM fields, and run an applied-knowledge diagnostic. E002 training requires a measured correctable failure and accepted data; all other branches are parked. Current counts are generated in PROJECT_STATUS.json.

## Recommended direction

Build a small, auditable US financial analysis model with reliable tools and staged trading evaluations. Start from a general instruction checkpoint, establish baselines, then perform targeted SFT. Use existing components selectively. Prioritize credible free sources; postpone paid acquisition until a measured coverage gap warrants it. Research findings support this direction but do not establish a profitable trading policy.

## What the survey changes

1. Add a matched domain-adaptation experiment informed by [FinDAP](https://github.com/SalesforceAIResearch/FinDap) and [AdaptLLM](https://github.com/microsoft/LMOps/tree/main/adaptllm): compare SFT alone with domain text plus instruction replay followed by the same SFT, or reading-comprehension transformations. Avoid assuming raw continued pretraining always helps.
2. Add an existing financial checkpoint, Salesforce Llama-Fin-8b, as a diagnostic comparison after resolving its model/base/data terms. It is not automatically the model to train, and evaluation overlap must be considered.
3. Audit free Yahoo-derived corpora and Common Crawl before paid news. Separate full text from summaries and publication claims from preserved snapshots.
4. Make timestamp validation a training-data gate. FNSPID preprocessing and FinGPT retrospective explanation generation show concrete risks worth preventing in our own pipeline.
5. Treat bloggers as attributed interpretation sources. Do not promote author sentiment, popularity or self-reported performance into financial truth or future-return labels.
6. Exclude X API content from the default fine-tuning corpus under the agreement inspected. Seek usable original publications and official data instead.
7. Prefer Qlib-inspired numerical baselines and LEAN/Optopsy candidates over building all financial simulation and indicator code from scratch. No framework is selected until assumptions and data contracts fit.

## Proposed component choices

| Component | Initial choice | Reason and alternatives |
|---|---|---|
| Language model | Qwen3-8B remains provisional initial control | Compare Qwen3.5-9B and a qualified financial checkpoint; do not choose by finance branding |
| Training objective | SFT first | CPT/instruction-replay and preferences are evidence-driven branches |
| Training implementation | Minimal pinned PEFT/TRL or a qualified LLaMA-Factory/Axolotl recipe | Finance research scripts are references, not infrastructure commitments |
| Numerical forecasts | Simple rules plus a tabular model | Establish whether text/model training contributes anything |
| Financial calculations | Deterministic tools and verified formulas | Model explains and uses results; tests catch unit and convention mistakes |
| News ingestion | Small provider-neutral schema; free archives/official sources first | OpenBB and FinNLP provide patterns, not archive rights/completeness |
| Knowledge retrieval | As-of evidence store with original/version metadata | Retrieval indices enforce timing and split isolation |
| Equity replay | Compare Qlib/LEAN and lightweight alternatives | US conventions and realistic fill timing must be explicit |
| Options research | Optopsy screening and LEAN lifecycle evaluation candidates | Need real historical chains and independent portfolio accounting checks |
| Agent memory | Minimal rolling evidence first | FinMem-inspired recency only if it beats a simpler baseline |
| Evaluation | Original capability cases plus selective public benchmarks and prospective testing | General finance scores are insufficient |

## Training experiment sequence

E001: untouched model, no tools vs same model with tools. E002: SFT with the same tools. E003: SFT versus domain adaptation plus the identical SFT, with controlled data/compute comparisons. E004: preference optimization against measured error categories. E005: matched model comparison. E006: incremental economic value and source ablations. Do not run all branches automatically; each branch needs a testable failure/hypothesis.

Use data quality, coverage and reviewer effort as primary scaling controls. Fix the trade horizon and as-of conventions per episode. Add stocks and options cases across days to months; do not truncate curriculum to one broker's present capabilities. Keep numerical prediction, narrative quality and action economics separate.

## Data organization

Raw immutable references and manifests feed normalized article/release/price/contract tables. Derived examples reference those records and their transformations. Train/validation/test registries prevent event/issuer-document duplicates from crossing boundaries. Outcomes and realized returns stay in separate label tables. Keep provenance and quality status on every derived example. Heavy files remain outside the planning workspace.

## What remains unresolved

Exact dataset licenses and rights chains; source-specific date coverage; reconstruction of FinDAP mixtures and loss masking; original revisions for inspected repositories; free historical options breadth/long maturities; survivorship-aware equities; historical consensus; complete Yahoo archive coverage. Repository inventory and source index explicitly distinguish inspected findings from unreviewed leads.

The research is broad but not an exhaustive scan of GitHub or the internet. No training run, historical return replication, paid subscription or bulk corpus acquisition has occurred. Use the tracker to continue evidence gathering rather than treating this checkpoint as a finished market-data due-diligence exercise.

## Further reasoning and data-design findings

Fin-R1 and Fino1 add financial QA SFT-to-verifiable-reward references; consider a tightly scoped numerical-reasoning experiment only after the baseline identifies a need. Fin-o1-8B offers a same-Qwen3-base diagnostic checkpoint pending its gated research/use conditions and benchmark-overlap checks. Trading-R1 is a trading curriculum paper reference, but the current linked repository is a research terminal rather than an established reproduction of its trainer. Keep these artifact identities separate.

The [data-routing blueprint](../03_data/data_design.md) now states what each source should teach, which labels can be calculated, which require reviewer judgment, and what gates a smaller collection/labeling worker must pass. This makes source selection serve capabilities instead of allowing whichever large corpus is easiest to download to determine the model's behavior.

## Public post-training recipes now translated into experiments

The [post-training program](../01_strategy/post_training_program.md) is the operational strategy: fixed evals and a fair untouched baseline; small verified SFT; targeted feedback comparisons; deterministic financial/tool rewards; then a separate proper-score forecasting branch. [The evidence register](post_training_evidence.csv) distinguishes published lab methods from our proposed adaptations. Large-lab flagship recipes are not prerequisites to adapt an already instruction-trained small model.

The first [corpus plan](../03_data/first_training_corpus_plan.md) specifies source bundles and routing. A 1000-example seed mixture is a proposal to test with learning curves, not a proven sufficient dataset size. Teacher fluency, preference agreement and historical prediction correctness are different signals. Exact template masking, reward normalization, loss reduction and inference budgets are experiment variables.

The evaluation suite now includes real-source availability distinctions plus hypothetical index settlement, adjusted deliverables and profitable-direction/unprofitable-option examples. Binary and quantile/interval forecast diagnostics are runnable; independent review, dependence-aware uncertainty and sealed promotion cases remain. Evaluations can proceed before bulk corpus preparation.

Numerical foundation models are optional forecast controls and tools; see [model selection](../02_models/model_selection.md). Generic time-series leaderboard gains do not establish stock-market edge. Qualify their training overlap just as for language checkpoints.

## Latest refinements to the core recommendation

The plan now covers [four financial task environments](../04_evaluation/environment_contracts.md), conditional retention-aware SFT, reviewer-efficient failure selection and explicit continuous forecast scores. These improve the experiment design without committing to every branch. The next operational training sequence remains: adjudicated evals and source pilot, strongest fair untuned baseline, then the smallest intervention that addresses measured failures.

Free-first qualification improved: official MIT/Yale/NYU materials support foundational lessons; a Calculated Risk pre-release archive supplies a concrete reported-consensus lead; OCC memos support exact contract events. Broad historical coverage is still not established by these samples. A Common Crawl browser query reached the real index but the bounded Yahoo endpoint returned HTTP 504; no archive rows were obtained.

A follow-up Yahoo-regression loader inspection found a path-specific auxiliary-feature alignment risk and missing targets converted to zero without a returned item mask. Another factory avoids the alignment issue, and downstream losses were inaccessible. This reinforces using a narrow audited pipeline rather than adopting a research repository's entire data path.

## Further qualification: methods and execution interfaces

The public Bridgewater/Thinking Machines work is especially relevant to expert financial document judgments, but does not establish forecasting or trading skill. The program now separates stored teacher demonstrations, frozen-base retention and student-rollout teacher feedback. Task batching is a controlled conditional comparison rather than a required recipe. Reward-noise research reinforces separate audits of reference answers and verifier equivalence.

External benchmark integration must be tested as software: correct tasks can be misgraded. FinChain supplies useful symbolic designs but its inspected parser/tolerances cannot be our unqualified options oracle; RealFin motivates complete/missing-premise controls. Direct Dolt access is now verified on a tiny sample, while timestamp meaning and long-expiry coverage remain unresolved. No inference, training or economic backtest has run.

## Latest implications for the first execution handoff

The source plan now has stronger concrete free routes: older Commerce/BEA releases through FRASER, Defeat Beta's published Yahoo-derived news/transcript files, NIST Reuters research windows, and named Econoday survey previews on public partner pages. These routes fill different needs; none establishes one complete decades-long news/chain/consensus warehouse. Prefer a bounded metadata and quality pilot over importing every newly found collection.

The first smaller-worker assignment is a proposed 24-task preparation pilot with explicit accepted/rejected/adjudication records, independent checks and a native-template audit. It uses training-owned events/templates, excluding all visible development fixtures. No teacher generation has run. Domain text, verified demonstrations, forecast outcomes and preference judgments have distinct labeling requirements.

The eval starter now has 23 cases and seven source extracts. Binary and continuous quantile diagnostics are runnable; eight continuous engineering tests and a CLI check passed. A source-based CPI case checks arithmetic against a named survey while rejecting invented predictive intervals or preserved-version claims. Expert adjudication, sealed ownership, baseline inference, dependence-aware uncertainty and market replay remain outstanding.

Trading-specific papers sharpen the controls rather than overturning SFT-first. Preserve exact per-turn context if compaction is introduced, compare full eligible opportunity sets, distinguish class/format/tool rewards from proper forecast scores, and keep lawful simple momentum as a benchmark. The refreshed model shortlist includes optional independent-family and larger controls; one frozen model begins adaptation after reviewed baseline results.

Further primary-source qualification separates macro observations from surveys, event-window reactions and model decompositions. NY Fed survey responses gathered before a meeting are published later; USMPD reactions are post-event outcomes; FRED-MD vintage bundles can themselves be rewritten. Each is useful for a different task, but none should acquire an earlier availability timestamp simply from the date it describes. Source records and macro worker instructions preserve these distinctions.

Free equity follow-up adds released OpenSourceAP factors, community index reconstruction, delisting leads and prospective directory capture. The selected membership code enriches historical rows with current metadata; a separate delisting helper assigns assumed loss/recovery policies. Reuse qualified components rather than whole pipelines. Raw prices, exact historical membership, metadata vintages and terminal economic outcomes remain separate qualification problems; paid Norgate is only a gap comparison. No broad survivorship-safe market panel has been established.

## Consolidated review and latest practical routes

The [detailed handoff](../00_project_handoff/RESEARCH_AND_TRAINING_SUMMARY.md) and [requirements](../00_project_handoff/GOALS_AND_REQUIREMENTS.md) consolidate the current strategy for user review. Public publisher interview text and annotated earnings calls can precede video processing. Official QuantConnect listings offer free hosted equity/index-options data access, with separate local-download products; this is a candidate replay route, not a local training warehouse. Preserve Alpaca indicative versus actual OPRA feed semantics. E018 tests answer-correctness confidence separately from future-event forecasting. These refine the same baseline/verified-SFT-first recommendation; none is a completed model, corpus or replay result.

## Resumed discovery: books and their companion code

The new [book curriculum](../03_data/books_and_curriculum.md) and [66-title/edition catalog](../03_data/book_index.csv) connect foundational finance, probability, forecasting, options, technical methods and research discipline to C01–C12. Free full author references are separated from paid classics' samples. Actual author download redirects replace stale familiar PDF paths; public reading and usable corpus status stay distinct. A ninth worker specification defines a bounded chapter pilot, without authorizing bulk extraction or changing SFT-first.

Selected immutable book-companion code matters as much as reputation: Palomar's inspected stock builder uses whole-period missingness to select columns and differs from its documentation's upstream-source description. ISLP's random resampling teaches a non-market example and requires chronological adaptation here. Reuse concepts and small audited components, not a whole example panel as presumed investment truth. No books, binary example panels, model inference or market replay were acquired/run.

## Yahoo access improvement after book discovery

A later direct metadata probe and a single 68,843-byte range request now establish a working Common Crawl legacy-Yahoo retrieval route, superseding the earlier failure-only access status. The selected December 2013 WARC response matches an Apple/ABC News URL and contains publication metadata, but is explicitly truncated and captured months after the claimed publication. Selected current-prefix queries returned no matches or timed out. Preserve these distinctions; a working range request is progress toward an acquisition plan, not proof of a complete freely usable news history. Exact evidence and worker acceptance rules are linked from the archive plan.

Further S137 qualification now has an immutable public revision, actual US file sizes and a news-footer SHA-256 independently matched through HTTP 206 range reads. No data rows were fetched. This turns an inaccessible-document lead into a reproducible metadata inspection route while leaving coverage/fidelity/availability unresolved. Worker 03 gives the row-group planning step and byte ceilings. A selected portfolioBacktest upstream downloader also has a default full-window nonleading-missingness stock filter; preserve requested universes and failed-download manifests before considering engine reuse. Current catalogs: 246 sources, 114 repositories, 78 methods records, 25 author candidates and 66 books/editions.

## Book-to-code and annotation follow-through

Jansen's current repository now documents third-edition workflows, while the 2020 second edition has its own branch. Selected case READMEs expose useful cost/source/holdout questions; the book's entire pipeline is not adopted. A publicly listed daily-equity sample is separate from licensed options inputs. P076's primary abstracts emphasize that implementation costs and hedge frequency materially change option-strategy results; exact methods and our reproduction remain pending. This supports net-cost matched evaluation, not a new required short-straddle policy.

A news-theme/KG derivative adds annotation design, not independent archive coverage. Its visible dateline-to-ticker error illustrates why generated entities, themes and sentiment need claim-level checks. Use plain grounded retrieval as the reference before any graph complexity, and keep source documents distinct from generated interpretations. An older FinBERT Yahoo corpus claim remains a provenance lead, not a verified download route. Current inventories have 66 book/edition records, 246 sources, 114 repositories and 78 methods records.

Indicator references now sharpen C02 into formula/parameter/availability/plot-time requirements, including unfinished bars and delayed pivots. V34/D018 adds an original self-contained timeline check; 24 structured known-answer controls and six negative variants passed. No model ran. The selected Jansen options implementation explicitly approximates missing-contract exits using prior quotes and expiry through cash intrinsic, with premium-normalized cohort returns. Those are useful disclosed study conventions but cannot silently become actual fills, complete physical-delivery mechanics or funded account ROI in our replay.

Risk-book follow-through adds Danielsson's free companion notebook/slides, Gentle's dated-data examples and Meucci's advanced reference. Current book count is 59; S232 is an unacquired author-hosted snapshot lead. P078 qualifies joint VaR/ES scoring at abstract depth. This reinforces defining the forecast target before its reward; retain binary/quantile controls first rather than adding every advanced method. No tail objective or model was executed. Current live catalogs: 246 sources, 114 repositories, 78 methods records and 25 author candidates; evaluation remains 34 families/24 development cases, with nine worked explanations and nine worker specifications.

Wayback now adds a genuine pre-2008 legacy Yahoo route: exact metadata/replay checks reached a February 2000 homepage and an August 2000 Business Wire section/article. Observed old hosts guide later discovery; broad-prefix timeout is not archive absence. OpenStax's public catalog API also resolved its exact 2e PDF, with a successful bounded HEAD check. Archive and book evidence are saved under access_probes; no raw article/book corpus was persisted. The consolidated handoff now incorporates these findings without repeating earlier partial counts.

Further historical sources distinguish public report PDFs, selected university-digitized reports and separate NARA metadata systems. The pre-EDGAR catalog is not a full text warehouse; proposed-sale records are not executed insider trades. Berkshire/Oaktree writing supplies secondary concept material with original dates and selection caveats. Broader finance classics are cataloged without shifting the first corpus into long-term asset allocation. Chronos-3 is now a pinned public numerical candidate, with text/aggregate outputs as separate qualified comparisons and no inference result. Current live totals: 246 sources, 114 repositories, 78 methods records, 25 authors and 66 book/edition records; 34 eval families and 24 development cases.

## Targeted evidence after review

The chronological-control gap now has concrete optional leads (S247–S250; P079–P083), with pinned official metadata, a three-row schema preview and selected loader code. Artifact availability has advanced beyond literature discovery; historical purity, data lineage and actual task performance have not been established. These controls do not replace the first financial instruction model or require new pretraining. No current-model date prompt can erase learned future information.

FRASER title144 (S251) is a free older employment-document route. S252 adds issuer-side ETF identity/definition and file endpoints, while tiny Yahoo/Stooq requests failed without retries. Keep the pilot's official text, event calendar, market close and outcome accounting as separately qualified components. For live totals consult PROJECT_STATUS.json; record count growth is not readiness.


A subsequent revision-matched ChronoInstruct check establishes a packaging issue beyond a count discrepancy: two of five source-boundary previews carry classifier rejection label 1 / confidence 10. The released split must not be treated as prefiltered accepted supervision. Source frequencies are available through hosted statistics without a corpus download. Worker06 now requires explicit label parsing/filter accounting and independent retained-content audit; checkpoint contamination is not inferred.


A bounded S044 compressed-prefix inspection confirms that the Yahoo-derived record format mixes original-looking text with future/current price enrichments and generated affect labels. The observed naive publication clock and later claimed download need separate provenance qualification. Worker03 now enforces an explicit model-input allowlist and separate price/outcome stores, rather than assuming a dataset row is contemporaneous evidence. This is a preparation contract improvement, not an accepted historical article.


Availability self-audit led to ledger schema1.1: actual first-public time stays nullable, a demonstrated later bound is separate, and operational usable_from includes the declared ingestion delay. The scorer checks that arithmetic against decision time. This represents a verified archive capture honestly without treating capture as original publication; qualified printed issue records can support their own date-level bounds. Statistical self-audit likewise maps actual label intervals into observed decision origins, avoiding the mistaken equivalence between twenty trading sessions and twenty monthly releases. These are engineering improvements; power, semantic source validation and economic evidence remain unexecuted.


Two actual2023 BLS release versions now have same-day Memento times and payload digests matched to CDX. The working route was the rolling publication URL, not today's date-specific archive copies. This closes a narrow as-of-input feasibility question and yields a finite development handoff; prices, target/reference conventions, numerical baselines and model exposure remain separate blockers. No market forecasts or training ran.

## Targeted data qualification beyond the review checkpoint

Shiller's current public site supplies a working linked XLS endpoint (HEAD only) after the former Yale URL failed. Monthly-average prices and interpolated earnings/dividends make it an optional long-regime/context source, not daily labels or pre-inception ETF prices. Nasdaq's rendered historical page yielded no rows. Stock Analysis displayed recent data but has an explicit no-AI/ML-training condition; it is excluded from training collection. Exact routes and limitations are in the source index and worker08.

Dolt's repository license is now directly verified at an immutable SQL AS OF revision, closing a declaration gap without establishing original market provenance. A commit in the API URL path failed; SQL AS OF on the ordinary branch endpoint worked. Two small pinned SPY aggregates show roughly two-to-seven-week expiries at the selected2019/2023 dates, leaving long maturities unqualified. A newly reviewed small downloader's all-leg coverage idea is useful, but its stress checker omits absent dates/windows and can falsely signal success. Worker04 now requires an independent opportunity calendar and full entry/holding/exit/lifecycle coverage. Its blanket return-upper-bound claim is rejected. No external repository code, full chain export or strategy ran.

S255 adds a concrete public price/action route: pinned Dolt stocks schemas, two SPY daily bars and two2023 distributions were retrieved through bounded SQL. The absence of price-basis/source/quote-clock and complete action fields prevents immediate adoption. Worker08 now specifies a finite independent cross-check and bounded-window gate. This is stronger access evidence than a download button, but not an accepted market panel.

The official VIX CSV route now has a bounded2048-byte schema preview. The first1990 rows repeat closing values in all OHLC fields, reinforcing that field names alone cannot establish intraday extremes. VIX/VXO method and pre-live/backcalculated distinctions remain in the source/worker contract; no full history, volatility-target study or option strategy was acquired/run.

S256 adds an optional public longer-horizon professional-forecast reference, Livingston. Official documentation/data/errata distinguish its current SPIF series from older discontinued stock-index forecasts; the workbook and release-date routes have HEAD200. Worker02 fixes horizon, aggregate, index-basis and original-versus-corrected-version requirements. No respondent/workbook corpus was acquired. This supports the retained months-and-longer scope without adding another active training experiment.

The earlier2000 Yahoo replay now has a concrete article-body/version audit. Its supersession link led to a second same-day capture with a verified CDX payload digest. The marked body HTML is identical across the two versions while the full pages and embedded timestamps differ. This supports separate page-version/body identities and an earlier-body availability bound, not backdating the later wrapper. Worker03 now excludes quote sidebars, follows supersession relationships and keeps attributed issuer claims distinct from verified sales/outcomes. No article corpus was persisted or accepted for training.

Both sampled S255 closes now agree with selected public issuer filing references. The filings share a stated Bloomberg source and disclaim independent verification, so this is cross-publication agreement rather than proof of independent feed accuracy. No action/OHLC/volume or historical-completeness gap is silently closed; source provenance and exact adjustment conventions remain pending.

December7 rate-context follow-through qualifies Treasury CMT conventions and the Fed's optional long-history nominal-curve source (S257). The latter is a revisable staff research product posted weekly despite daily observation rows; zero, par and forward fields have different compounding. Its CSV HEAD returned403 while HTML definitions were readable. Worker02/04 now prevent silent par-to-zero substitution and unqualified short-end extrapolation. No bond strategy, rate history download or pricing run was added.

A tiny S255 lifecycle probe verified one AAPL4-for-1 split row against the known effective date; its paired quote query timed out and was not retried. This adds an action-orientation check while leaving raw/split-adjusted prices and volume unqualified. Failed requests remain part of the coverage evidence.

The ChronoInstruct primary paper now confirms the strict temporal-screen predicate and additional language/code exclusions; the accepted-stage count matches the earlier card. This advances recipe qualification while preserving the unresolved exact retained-record/checkpoint-manifest gap. Selected chronology tests are finite diagnostics, not proof of no exposure; the paper's next-day study uses paid news/returns and has not been reproduced here.

Qwen3 timeline research now separates internal-cutoff uncertainty from a public-artifact bound. The April2025 announcement has a matching archived payload; provider metadata declares identical selected/original weight objects, with a later tokenizer-config change. A later historical evaluation interval could be qualified through the full artifact/system chain, rather than assuming unknown internal cutoff blocks every later interval. No weight download, byte-level artifact audit, accepted test window or clean-result claim has occurred.

Continuous-score self-evaluation now includes an independently authored pinned scoringutils fixture, with three WIS values matching the local implementation. The regression suite has30 methods; current verification stores code/fixture hashes and limits. R-runtime comparison, statistical dependence/coverage and accepted market data remain separate unfinished gates.

A pinned FinGPT Forecaster recheck confirms that the selected teacher/split/mask paths still need adaptation for this project. The teacher sees the return bin; the live profile includes generic leadership wording; missing-test fallback shuffles; pad=EOS prompt labels require an actual loss audit. Reuse the architecture of the data flow only after those boundaries are repaired, not as evidence of verified ex-ante reasoning or trading edge. No external trainer ran.

FNSPID timestamp preprocessing is now pinned and rechecked with two independent arithmetic examples. The selected path can label explicit Eastern clocks8/10hours early and fabricate midnight for date-only observations; actual released-row lineage remains untested. Worker03 requires subset-specific qualification rather than a blanket time shift. This is source-cleaning design evidence, not a claim that the entire distributed corpus is invalid.

S258 adds a concrete free versioned SEC timestamp-reference route, with an inspected manifest/license and tiny audit-sample prefix. Its correction claims remain author-reported, and two direct index checks were inaccessible. Primary SEC guidance independently confirms that acceptance, legal filing date and public dissemination differ, with no universal first-public timestamp. Worker01 now requires accession-level clock provenance, era/form-specific release handling and separate uncertainty classes; it explicitly avoids the default multigigabyte fetch. This closes a design gap without accepting a27Mrow corpus or certifying the reference's audit.

A pinned9.7KB Qwen3 tokenizer configuration confirms that native formatting and a trainer's effective loss-mask template can differ. Current TRL docs describe automatic Qwen3 patching for assistant-only loss. Worker07 and unfilled manifests now require native/effective template hashes, real role-label checks and packing/episode-boundary verification. No tokenizer, trainer, installed package or model was run. This turns the earlier FinGPT mask caution into a concrete first-SFT acceptance contract without adopting its recipe.


December11: the user-requested [SecondOrderAlpha study](secondorderalpha/README.md) inspects sixteen posts and two charts, with16 titles inventoried. Explicit reversal/divergence rules and upstream chart credits inform structured evidence/condition/update tasks. The plan separates author attribution from our proposed feeds, pattern replay from probabilistic forecasting, and both from costed options/equity backtests. Exact custom scripts, version bounds and verified edge remain unresolved. Present-page checks support selected event/calendar facts only. This supplements rather than replaces the active pilot/diagnostic order.

The pending FNSPID rights clarification now recognizes the inspected HF noncommercial condition as relevant to the declared research purpose. A broader GitHub notice need not become a commercial-permission blocker here; upstream provenance and source-specific temporal/content qualification remain separate.


December11 confirmed clarification: the SecondOrderAlpha-inspired analyst capability must be independently trainable as a standalone specialist with required general-market foundations, or additive to the broader specialist. Its [data package](secondorderalpha/data/README.md) declares reusable tasks, dependency manifests and a shared cross-route split registry; no corpus is accepted yet. Joint versus staged training remains a proposal, and shared records must not be duplicated or leak into sealed tests.


December11 reconstruction checkpoint: the user authorized two-to-three linked analyses and likely-setting validation. The [SMH reconstruction](secondorderalpha/reconstruction/README.md) now has483 bounded pinned rows, a matching483-session date set, three development packets with separate keys/outcomes and four local engineering tests. SMA20/50/200 and Wilder RSI14 match selected display values closely. A50/200 chart-label pairing was corrected transparently; exact custom scripts remain unknown. An untriggered repair invalidated and a later divergence/bounce stalled; quote-return origins differ from executable returns. This is not a model result, accepted historical training panel or strategy backtest. No SFT launched.


December11 causal development continuation: [the analyst reconstruction](secondorderalpha/reconstruction/README.md) now includes one fixed5/5-pivot/RSI14 policy replay, all17 pivot opportunities,3 qualifying divergences,1 pre-entry cancellation,1 losing completed trade (−5.9053% before costs), and1 pending setup across283 evaluation sessions. No parameter rescue was attempted; current-version/selection/price-only limitations remain. Twelve local test methods pass, separately from30 core evaluator tests. Fourteen original paired public diagnostics reuse the existing scorer with degenerate-answer controls; these are not model results or additions to the canonical28 starter. A separate newer source revision supplies four later sessions for the December6 context; the five-session target remains unresolved. S260 qualifies Ramp methodology/FRED routes and revision/access limitations. Training and model inference remain unexecuted; independent opportunities, original versions, model diagnosis and conditional corrective records remain next.


December11 further source/evaluation refinement: two bounded official ALFRED CSV probes now retrieve different RAMPAIALL snapshots (October56.7962743938% as requested December6, revised56.7371466726% plus November57.7617538453% as requested December9). Only147 response bytes; exact access evidence in secondorderalpha/reconstruction/ramp_vintage_access.json. Requested date labels are not actual intraday publication clocks. The training plan now includes a claim-level expert-briefing review rubric and cutoff-only reference interpretations for the three public contexts. A PATH-only check found none of ollama/llama-cli/lms/vllm; this is not a full installed-model audit and no runner/weights were installed or downloaded. Actual model diagnosis remains unexecuted.


December11 unchanged-rule transfer checkpoint: SPY483-row development sample collected under a recorded600-row/120KB ceiling after SMH results, with all483 session dates matching. Same5/5-pivot/RSI14 rule finds19 pivots,1 qualifying setup cancelled before entry and0 trades. Both correlated assets together still have only1 completed trade; no parameter or winning-asset selection. The shared replay now validates malformed OHLCV and records instrument/input hashes;13 local methods pass separately from30 core evaluator tests. See secondorderalpha/reconstruction/README.md. No model forecast, training or expert/edge claim.


December11 evaluation hardening: the module's existing-checker wrapper now reports a fixed seven-pair denominator for14 original questions; degenerate true/false/omission controls pass0 pairs. Fifteen local test methods pass independently of30 core evaluator methods. An unfilled claim-review form distinguishes supported facts, calculations, hypotheses, critical errors and reviewer outcome exposure; no expert adjudication is claimed. A seven-date older-SPY reachability probe returns four selected2015–2024 bars but no rows for the sampled1995/2000/2008 dates, so this route does not solve the requested decades-long evaluation coverage. No continuity, exclusion-of-all-earlier-data or predictive result follows from this sparse probe.


December11 relative-strength dependency test: four predeclared SPY-ratio/SMA candidates (52/200/252 daily;52 weekly, raw and percent scales) fail to reproduce two displayed values at four-decimal precision. Nearest52-day residuals are−0.002569/+0.007344; neither is a rounding match. No arbitrary search or private-script identity claim. Two additional arithmetic/calendar/prefix test methods bring the local total to17, separately from30 core evaluator methods. The original standard SMA/RSI findings remain. Exact author benchmark/smoothing/adjustment semantics remain a local source gap; transparent independently named methods can still be taught.


December11 status integrity: PROJECT_STATUS.json now derives module counts (3 reconstructed packets,14 paired questions/7 families,966 replay input rows,17 defined local test methods and1 completed trade) separately from the canonical28-case starter. Replay code/spec/input hashes are checked. The former market_backtest_run=false planning flag was stale after causal policy execution; it is now true with an explicit bounded price-only development scope, while model_run/training_run/qualified_predictive_edge_established remain false. This does not certify source chronology, expertise or economic validity.


December11 source-comparability follow-up: S261/T14 adds a public Census BTOS methodology dependency to cross-check Ramp interpretation, not an asserted author feed. Method note inspected; current workbook HEAD403 and download-page JS shell retained as access limits. The training plan now specifies instrument/cohort/version comparability and a proposed definition-break task; no table parsed, new runnable case or model score.


December11 executable handoff preparation:17 supplied-evidence requests are prepared for the pinned provisional Qwen3-4B/8B parent controls, without calling/downloading a model. The factory excludes answer/outcome files, strips scoring IDs/family labels from model messages, shuffles request order and hashes source/payload/code. This closes an A/B-label shortcut found during self-review. Executor metadata IDs must stay outside model text and be attached after generation. Field and episode reports remain separate; no protected test, accepted corpus or model-performance claim.


December11 desktop-pending/history checkpoint: continue the roadmap pre-desktop queue rather than wait for training hardware. The [US history plan](../03_data/us_equity_history_plan.md) records actual bounded FRED Nasdaq Composite1971/Nasdaq1001986 CSV access, SP500 ten-year/range-substitution limits, S262–S265 immutable membership reviews and two primary event checks. A current-anchor historical-cutoff bug and unsafe symbol normalization block uncritical pipeline reuse. Tiingo free-plan access is a documented candidate, not an authenticated sample; Alpha Vantage full daily output is premium. Membership, prices/actions and all-Nasdaq listings remain distinct. No bulk backfill, accepted historical panel, model call, training, purchase or new edge evidence.


December12 analyst-module review implementation: all F01–F10 accepted, no challenges. See [itemized response](secondorderalpha/review/RESPONSE.md). Fail-closed prompt schemas, imported dependency fingerprints, R3 prior evidence/as-of keys, bounded calendar/types, denominator-preserving adapter execution and deterministic episode derivations are implemented. Eight original broader integration prototypes and a25-record shared development split registry were added without model calls; protected custody, historical source acceptance, actual parent diagnosis and conditional SFT remain open. Original vulnerable audit evidence is preserved separately; mechanical results unchanged.
