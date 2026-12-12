# Search coverage, evidence and continuation queue

The dated notes below preserve previous discovery checkpoints. Current counts and active priorities come from PROJECT_STATUS.json and the ordered roadmap; earlier “live totals” are historical statements.

## What this record means

This is a category-level search log reconstructed from the research pass, not a transcript of every query or a claim of exhaustive coverage. Search engines, GitHub, author papers, official provider docs and model/dataset cards were used. Followed leads were checked against primary sources where reachable. Inventories record individual inspection depth and dispositions. Search visibility is not proof of quality, legality, completeness or availability.

## Search families and evidence reached

| Search family / representative terms | Primary evidence reached | Remaining depth |
|---|---|---|
| Financial LLM training; FinGPT FinDAP AdaptLLM FinMA InvestLM | Author repositories, FinDAP paper, implementation/config paths | Pin revisions; reproduce recipes only in later execution phase |
| Financial reasoning SFT GRPO; Fin-R1 Fino1 Trading-R1 | Author methods, financial model cards, Fino1 generation prompt code, Trading-R1 paper abstract and changed terminal README | Verify released trainers, source-disjoint evaluation and gated model conditions |
| Financial agents; FinMem FinCon TradingAgents AI hedge fund | Author repos and selected FinMem data flow | Trace feedback isolation; compare against one simple tool loop |
| Financial QA/search benchmarks; FinQA TAT-QA FinanceBench FinBen FinSearchComp | Author repos/cards, selective dataset previews | Source licensing and train/test context overlap; US-only task filtering |
| Yahoo Finance historical articles dataset archives GitHub Common Crawl | Two Yahoo-derived HF collections, FelixDrinkall README/license/tree, FNSPID implementation, official crawl indexes | Qualified small retrieval pilot and measured per-year coverage |
| Financial news corpus CCFinance Fine-News INFINI GDELT Webhose | Author cards, provenance, archive/index docs | Rights restrictions, capture latency and exact local retrieval feasibility |
| Free US equities delisted corporate action historical data | Official SEC and macro docs plus Stooq/WIKI/current vendor candidates | Delisting-adjusted total returns and identifier lineage remain major gap |
| Free historical options chains OptionsDX DoltHub options backtester | Provider FAQ/products, data notices, converters, Optopsy/LEAN source | Exactly free variants, long expiries, adjustments and independent price validation |
| US macro vintages release text archives | ALFRED, BLS, BEA, FOMC, FRASER, Census, Treasury, EIA, NY/Philadelphia Fed | Event-level release-time reconstruction and historical market consensus |
| Famous financial bloggers Kobeissi options education | Official author sites, selected institutional research, Cboe education | Post-level claim audits and reuse terms; several archives inaccessible |
| X archive terms YouTube captions | Official developer agreement and API docs | Do not import X into default training; source-hosted transcripts first |
| Publisher archives Factiva Reuters Bloomberg FT Seeking Alpha | LSEG docs, Dow Jones client README, Bloomberg product, FT legacy schema, SA offering | Contract-specific history/training rights; CNBC/WSJ group exact archive remains unresolved |
| Earnings-call public datasets | Strux author page, Rogersurf card; scraper/curated-list leads | Text rights, call-versus-transcript timestamps, source revisions |
| Ingestion backtesting evaluation tooling | Qlib/FinRL/LEAN/Optopsy selected code, news-please extraction, DataTrove docs/example | No engine adoption or repository execution yet |

## Prioritized continuation queue

0. **Evaluation in parallel, immediate priority.** Use the runnable synthetic starter, expand/adjudicate the 33 case families and build a small real-evidence packet. This does not depend on bulk corpus collection. See evaluation_implementation_plan.md.
1. **Free stock data quality.** Design a small comparison containing a delisting, bankruptcy, split, special dividend and ticker change. Confirm historical universe and total-return semantics. Free current-ticker histories cannot establish survivorship-free results.
2. **Free options entitlement matrix.** Enumerate OptionsDX exact zero-cost year/frequency variants and terms without checkout; inspect DoltHub schema/history and provenance. Cover 60–180+ DTE and adjusted deliverables before promising months-long options replay.
3. **Yahoo metadata pilot.** Resolve permitted uses for a selected corpus; pin manifest/hash; query a small crawl index sample using the worker spec. Earlier research-tool failures are inconclusive. No bulk bodies first.
4. **Historical consensus.** Distinguish SPF quarterly forecasts from per-release CPI/jobs consensus. Search official/academic/public archives; record missing expectations rather than inventing surprise values.
5. **Curriculum rights and answer keys.** Qualify selected official options lessons and primary releases; create a compact original expert-reviewed set. Audit worked examples with independent calculation tools when implementing the harness.
6. **Financial checkpoint qualification.** Fin-o1-8B offers a same-Qwen-base comparison; confirm gated use conditions and source overlap. Reconstruct FinDAP mixtures before a domain-adaptation experiment.
7. **Repository pinning.** Record commits for shortlisted code paths; trace FinMem feedback consumers, LEAN position-group margin/fills, actual FinGPT loss masking, TradeTheEvent split/timing code and FinSearchComp evaluator. No whole-repo audit claim.
8. **Author qualification.** Review representative relevant posts from Moontower, Grimes, Carver, Kobeissi and Calculated Risk. Record claim sourcing, conflicts, corrections and archive terms. Inspect unreachable Alpha Architect/Newfound/Epsilon sources only if they fill a real curriculum gap.
9. **Paid gap comparison.** Only after the above, ask which gaps paid data would close. Do not purchase retail reading subscriptions as a substitute for archive/training entitlements.

## Feasibility boundaries observed

Some Yahoo/terms/provider pages and exact archive API routes were inaccessible through the research tool; ordinary HF dataset/tree pages were accessible where API metadata routes failed. A failure is logged as inconclusive. Code was read statically; no repository suite, training run, trading simulation or provider subscription was executed. Local engineering verification now covers the development scorer, numerical payoffs, timezone arithmetic and binary forecast metrics. Five small official/issuer-source fact packets were curated; no article corpus or market history was downloaded. No model inference has run.

## Follow-up evidence

Common Crawl collection metadata was readable; its official about page dates crawl collection to 2008. Additional bounded Yahoo prefix/exact-host, Wayback sample/availability and sitemap probes were inaccessible through the research tool. S094 multi-source card provides more upstream leads but has noncommercial gated conditions; combined 1990–2025 history is not Yahoo coverage. Evaluation starter implementation and independent numerical checks now exist; model inference remains pending.

## Extended pass: public post-training and forecast controls

Reviewed primary methods/abstracts and released artifacts across OpenAI, Meta, Anthropic, DeepSeek, Qwen, AllenAI, NVIDIA, Microsoft, Google, Mistral and Salesforce, plus forecasting-specific academic work. The paper register records depth and limitations. Inspected open-instruct data setup and TRL objective/advantage/loss paths; neither trainer has been executed. Added a staged program, worker-generation checks, seed-mixture proposal, forecast contract and advanced eval designs.

Read official Chronos-2, TimesFM 2.5, Moirai 2.0 and FinCast artifacts as numerical controls. Exact versions matter; a future-dated Chronos-3 announcement in the live README is not treated as verified present availability. No numerical inference ran.

Free equity follow-up found a snapshot-archive project and a community cleaning pipeline whose current README uses paid Sharadar, despite stale search snippets describing FMP. Public code is not a free long-history data entitlement. Nasdaq current directories and subscribed historical Daily List serve different purposes. Continue targeted lifecycle qualification rather than declaring the equity gap closed.

## Further curriculum and evaluation depth

Qualified official NYU course/data/timing pages, MIT Finance Theory I course/exam/options listings, and an Open Yale options HTML transcript. Selected institutional teaching can precede video processing. Added contract-specific OCC memo evidence, Cboe settlement/strategy-index leads, and a concrete pre-release Calculated Risk expectation example paired with BLS. No full course, archive or option CSV was acquired.

Inspected selected QuantLib American Greek checks, published vollib scaling code, Nixtla quantile/scaled-score sections and scoringutils interval implementation. Added a continuous forecast-scoring contract and verified two original arithmetic identities with exact fractions; those are not market/model results. Four stateful task-environment contracts now connect the curriculum to trajectory training and executable evaluation. These environments are designs, not implemented simulations.

Remaining priority is depth on actual usable artifacts: source/version pilots and exact repository revisions, independent reviewer protocol and sealed cases, not indiscriminate corpus growth. Historical Yahoo completeness, survivorship/terminal equity outcomes, broad options-chain quality and comprehensive consensus remain open.

## Direct options and evaluator follow-up

DoltHub public SQL succeeded in the browser for table names, schema, two rows and an observed date/symbol expiry aggregate. One unrelated date/symbol query returned no rows; do not generalize that negative. The observed Saturday date requires clarification before replay, and long-DTE coverage remains unproven. A new earnings-pricing replication repository provides a documented commit/export lead, but its data counts and pricing findings have not been reproduced.

Scoped FinMem inspection ruled out the direct future-record argument in Test reflection in the inspected path; checkpoint-memory provenance still needs audit. StockBench current price fallback, corporate-action semantics, FinSearchComp parsing/aggregation, and TradeTheEvent timing assumptions now have concrete code notes. FinChain/RealFin add symbolic and missing-premise evaluation designs; FinChain numeric parsing requires qualification. None of these repositories ran.

Public Bridgewater/Thinking Machines judgment training, on-policy distillation, GKD, reward-noise studies and agent reliability guidance have been incorporated as conditional comparisons. Prioritize a validated task/checker and teacher interface over accumulating optimizer names. The catalogs now contain 120 sources, 86 repositories and 52 research records; counts are not approvals.

## Current follow-up checkpoint: deeper qualification

The catalogs now contain 132 sources, 96 repositories and 61 research records. The development starter contains 21 cases, including five small official/issuer evidence packets; these are not model results. Scoped findings now include NeMo finance tool-date enforcement, FinanceReasoning numeric normalization, QF-Bench convergence checks and TA-Lib version-sensitive conventions. Public NVIDIA teacher routing and finance artifacts inform conditional comparisons, not an automatic full-pipeline adoption.

BEA's 2000 original-release page and FRASER Commerce collection 6148 provide a concrete older macro-document route. FRASER title JSON was readable; the title API was inaccessible and documentation content did not render fully. Long-history coverage still requires an issue manifest and OCR/vintage pilot. Updated the macro worker contract rather than downloading history. Remaining priorities include publication-qualified equity lifecycle data, options chain/lifecycle validation, pre-release expectations, sealed adjudicated cases and immutable repository pins.

Quantile/WIS diagnostics are now implemented with eight engineering tests; external reference-package validation remains pending. Economic-evaluation follow-up adds DSR, PBO and SPA primary evidence plus scoped arch code qualification. Current totals are 132 sources, 97 repositories and 64 research records. The next statistical implementation needs matched data and a registered dependence design; no historical strategy result has run.

Further follow-up: S133–S137 add volatility-index context, an unavailable realized-library route, official Reuters research windows, an unofficial headline index and a concrete Yahoo-derived Parquet candidate. Current totals are 137 sources, 100 repositories and 68 research records. AURA v4, Trade-R1 and selected AlphaQuanter code inform context-state integrity, opportunity-selection controls and reward decomposition. The smaller-worker handoff now specifies a proposed 24-task quality pilot plus an unfilled record template. No teacher generation or package/training execution occurred.

Current continuation adds named Econoday Consensus Survey previews on public Fidelity partner pages, including readable 2005 and 2010 reports. R006 joins one preview to the BLS release and checks survey-range/availability overclaims; 22 runnable development cases now use seven tiny source extracts. Original pre-release versions and broad coverage remain unverified. Current catalogs: 141 sources, 101 repositories, 69 research records and 21 author candidates. Source-specific smaller-worker instructions have been updated.

Further continuation: official SF/NY Fed archives, survey publication delays, USMPD event windows, PCE decomposition and FRED-MD revision practices qualify different macro roles. Equity follow-up adds OpenSourceAP released factors, pitindex, two lifecycle discovery/capture projects, selected delisting handling code and a paid Norgate scope comparison. Current catalogs: 152 sources, 106 repositories, 71 research records and 21 author candidates. No bulk files or external repository code ran. Next: independent expert-case ownership/review design; qualify a lifecycle evaluation example and exact source/label clocks; continue long-news/archive and options gaps without conflating metadata with usable full history.

A lifecycle evaluation now adds V33/D017: exact cash/successor-share accounting and an unresolved-delisting control. There are 33 families and 23 runnable development cases (17 synthetic, six source-based), plus eight worked explanations. The 23-case known-answer control and four D017 negative controls passed; these are engineering results only.

## Consolidated review handoff on December 5

Current catalogs contain 166 sources, 110 repositories, 75 research records and 21 author candidates; 33 eval families and 23 development cases remain engineering assets. Latest qualification adds public publisher/call text, hosted options replay access, derived-feed distinctions and E018 correctness-confidence comparisons. The new 00_project_handoff folder contains the long summary and confirmed requirements with source locations, training sequence, blockers and next steps. The user requested review before research resumes; no training or bulk preparation is running.

## Research resumed: book coverage

The user resumed research and requested reputable finance/trading books with free download routes. This supersedes the earlier review-pause note above. Current state: 246 sources, 114 repositories, 78 methods records, 25 author candidates, 66 book/edition records and nine worker specifications. Eval/task counts remain 33 families and 23 runnable development cases.

Search families added: author-hosted free finance/probability/statistical-learning books; official options textbook editions and excerpts; systematic-validation references; technical-analysis and swing-practitioner titles; official companion repositories. Primary routes include OpenStax, OTexts, Stanford/Harvard author pages, Palomar, Welch, Pearson, Wiley, McGraw Hill, Penguin Random House, Oxford, Harriman House and author sites. Full versus partial access and actual inspection depth are in book_index.csv. No claim to read every title or establish every latest edition.

Selected free forecasting/backtesting sections and immutable companion code were inspected. Remaining: qualify bounded chapter extraction and independent answer keys; continue missing capabilities rather than collecting repetitive books; identify a sealed evaluation ownership/review workflow; continue Yahoo archive and long-expiry/lifecycle gaps. Books are knowledge references, not a substitute for point-in-time evidence and realizable economic outcomes. Frozen prior ZIP remains unchanged.

Latest Yahoo follow-through: direct CC-MAIN collection listing and selected legacy 2013 prefix queries worked. One actual 68,843-byte WARC range returned 206, matched target metadata and exposed truncation plus a roughly ten-month publication/capture gap. Selected modern-prefix requests returned explicit no matches or timeout. Access feasibility has advanced beyond the older browser-only failure; source completeness, content integrity and year-level coverage remain unresolved. Exact evidence is in access_probes/yahoo_common_crawl_2026-12-05.json. Add truncation and publication/capture-gap diagnostics to the worker pilot; no broad archive scan or article corpus acquired.

December 6 S137 follow-up: actual immutable README/spec, API file listing and independently matched news-footer hash now qualify the metadata/range route. No row groups or bodies were fetched. Worker 03 next parses footer metadata with an existing qualified reader and estimates selective retrieval within a byte ceiling; history/fidelity/timing are still unresolved. A pinned portfolioBacktest downloader review adds default future-missingness selection and failure-manifest cautions. Live totals are 246 sources, 114 repositories, 78 methods records, 25 authors, 66 book/edition records and nine worker specifications.

Book-to-code continuation adds Jansen second/third editions and selected case-study documentation; a public daily-equity sample is distinct from licensed option inputs. S223 news KG/themes reuse the existing news family and expose a visible dateline entity-linking error. P076 options-cost abstracts and P077 FinBERT corpus/provenance lead were added without claiming reproduced methods or a new free large archive. Current totals: 246 sources, 114 repositories, 78 methods records, 25 authors and 66 book/edition records. Highest-value next depth: relevant case code/data notices and selective row-group metadata; independent eval adjudication remains unexecuted.

Latest implementation/eval refinement: S226–S228 qualify chart/indicator temporal semantics. C02 now separates computation, first availability, plot coordinate and provisional/final status. V34/D018 brings live counts to 34 families and 24 starter cases; positive controls and six intended temporal errors verified the scorer without inference. Jansen's actual pinned HTM implementation uses explicitly assumed prior-quote exits/cash-intrinsic expiry and premium normalization; record these limitations before any engine reuse. Catalog source count is 228, with repository/method/author/book counts unchanged at 114/77/23/56.

Risk-reference pass adds B057–B059 and S232, plus Danielsson to author candidates. His free notebook/slides are distinct from the commercial print book; Gentle provides partial companions and old adjusted snapshots; Meucci's full free text is unestablished. P078 records joint-tail scoring at abstract depth, without implementing an ES reward. Live totals: 246 sources, 114 repositories, 78 methods records, 25 author candidates, 66 book/edition records, 34 eval families and 24 development cases. No inference/training/bulk acquisition.

Latest depth: exact Wayback requests and bounded replay work for sampled 2000 Yahoo navigation/Business Wire article; legacy hosts are now observed evidence. Broad prefix timeout remains separate. OpenStax 2e's real PDF field was recovered from its official public catalog API and returned HEAD 200. Capability readiness and the consolidated handoff were reconciled; eval suite version is 0.2 after D018. No corpus/model/replay result claimed.

Extended discovery adds AnnualReports issuer listings, NARA's distinct historical record systems, Columbia's small public report collection and free official Oaktree/Berkshire reference routes; access evidence records metadata versus bodies and item versus report counts. Broader finance classics fill statement-analysis and competing-market-view references without changing the swing/options priority. Chronos-3 now has public pinned card metadata; optional numerical comparison only. Latest totals are 246/114/78/25 source/repository/method/author records and66 book/edition records. Eval suite0.2 has34 families/24 cases. No whole book, archive scan, model inference or training ran.


## Review-driven targeted depth, local December 6

Completed evaluator/schema/fixture corrections and ordered pilot/training gates; no model/data job. New depth targets historical memory and macro/ETF input qualification. DatedGPT and ChronoGPT artifacts/cards were pinned; selected chronological curation and memory-detection methods were inspected. A three-row ChronoInstruct preview confirms nested conversation and classifier-label shape but does not resolve a model-card/dataset-count mismatch. Selected ChronoGPT loader code ignores revision kwargs and truncates effective context; qualify integration before any vintage comparison.

FRASER title144 metadata and one early employment release establish a concrete older document route, not complete clean historical coverage. ALFRED revision dates are not a full release-event calendar. One Yahoo SPY chart request returned 429 and one Stooq CSV route 404; no retries or accepted price rows. Issuer definitions/file endpoints provide action/NAV references, not an independently qualified daily close series. Next depth: precise source/version inventory, exact ETF price/total-return semantics and a qualified small ledger. Statistical thresholds need development data; do not invent readiness.


ChronoInstruct depth update: hosted statistics match the pinned dataset revision and report full split/source counts. A direct five-row preview at source boundary 1100 exposes two label 1 / confidence 10 records. Treat released split packaging and actual checkpoint training as separate questions. No model execution or full dataset acquisition; no default import. Next useful artifact is the actual filtering/training manifest, not more random corpus rows.


Independent reconstruction source review adds explicit post-release filtering as a plausible explanation of the count gap, but no verified original-training manifest. Its missing-confidence acceptance, unpinned data/cache and packing boundaries need repair before reuse. No further random previews are needed to establish the packaging problem. The linked public OptionsDX sample returned 406 to one HEAD request; stop there, retain the source lead and qualify a normal permitted acquisition later.


S044 depth now includes one complete leading record from a pinned 2017 compressed prefix, with explicit byte ceilings and no retained article body. Mixed price/affect annotations and unqualified timestamps require allowlisting and independent version evidence. Do not expand into more random article reads before those interfaces are qualified. The safe row fetch/clean design is source-specific and ready for a later bounded worker assignment.


Exact Wayback follow-up strengthens an existing sample rather than adding catalog breadth: the 2000 Business Wire/Yahoo replay matches the archive CDX payload digest. This supports a capture-bounded version, with original first-public clock still unknown and no semantic extraction/full-archive claim. Schema 1.1 can represent that honestly as a nullable first-public clock plus a proven later bound and explicit ingestion delay.


BLS release-version depth: two exact date-specific archive queries returned no same-day matches. The official-index rolling publication URL then yielded same-day captures; bounded replays matched CDX digests and Memento UTC times. Worker10 defines a two-event public-development qualification task with byte ceilings and no automatic expansion. Further arbitrary dates are not needed before the worker/audit interface and price panel are qualified.

## Targeted long-history and price-route follow-through

S063's failed legacy Yale route now has a public linked XLS route with HEAD 200 at shillerdata.com, independently cited by a Yale Cowles paper. Methodology—not workbook rows—was checked: monthly-average prices, interpolated earnings/dividends and a historical CPI splice limit its role to context/regime work. S253 Nasdaq rendered no historical rows; S254 Stock Analysis displayed recent data but explicitly disallows AI/ML training. Neither closes the accepted daily-price/action-panel gap. Worker08 records the qualified next job and exclusion. No workbook, export or price corpus was fetched.

S255 subsequently returned two SPY daily bars and two distributions with pinned schema/response evidence. Exact adjustment/volume/currency, original vendor, action completeness and independent cross-checks remain unresolved. The finite qualification job is in worker08; do not expand to bulk history or call the proposed pilot ready.

Longer-horizon expectation follow-through now includes S256 Livingston: official documentation, discontinued-series warnings, historical correction records and median/release-date workbook HEAD checks. Qualified potential role is an optional named forecast reference; original release availability and actual workbook rows remain uninspected. Current counts remain centralized in PROJECT_STATUS.json.

S010's formerly unreviewed rate entry now has primary FAQ evidence; S257 adds a distinct revisable fitted-curve reference. Current short-end rates, historical publication versions and actual discount-factor construction remain qualification tasks, not solved inputs. These support requested equity/options analytics only.

Filing-event follow-through: discovered and pinned a free corrected submissions reference S258; manifest/license and4KiB audit-sample prefix only. Original SEC dissemination/availability guidance was also inspected. Exact acceptance-clock corrections and release-time bounds remain different jobs. Next: bounded accession evidence and selected runtime-code audit if needed, not a full warehouse download or a one-CIK timezone heuristic.


December11 targeted US-history dependency: actual Nasdaq index1971/1986 CSV access and current SP500 range-substitution behavior recorded; four membership projects pinned/selected code reviewed (S262–S265), with two primary-event matches. See [history plan](../03_data/us_equity_history_plan.md). Next research should audit finite membership changes, aliases and ETF actions/terminal coverage, not add more undirected ticker-list repositories. Free Tiingo quota qualification is distinct from data access; no account created.
