# Implementation findings and reuse decisions

Static inspection on 2026-12-04. Files below were read through public repository views. Default-branch snapshots were used; exact commits are not pinned, so re-pin and recheck before implementation. No remote code was executed and no claimed return was reproduced. These are scoped observations, not whole-repository audits.

## FinGPT Forecaster

[data.py](https://github.com/AI4Finance-Foundation/FinGPT/blob/master/fingpt/FinGPT_Forecaster/data.py), [prompt.py](https://github.com/AI4Finance-Foundation/FinGPT/blob/master/fingpt/FinGPT_Forecaster/prompt.py), [basics.py](https://github.com/AI4Finance-Foundation/FinGPT/blob/master/fingpt/FinGPT_Forecaster/basics.py), and [train_lora.py](https://github.com/AI4Finance-Foundation/FinGPT/blob/master/fingpt/FinGPT_Forecaster/train_lora.py) inspected. Useful reference for structured news inputs and adapter SFT. prompt.py supplies the subsequent return category to the teacher and requests a supporting explanation: outcome-conditioned rationalization can teach hindsight. It also fetches current company profile information. basics.py uses an assumed 45-day reporting lag rather than exact filing availability. Replace these with as-of provenance and generate explanations without revealing the outcome; attach outcomes separately. Do not reuse its data or scores as evidence of trading edge.

## FNSPID

[data_processor/preprocess.py](https://github.com/Zdong104/FNSPID_Financial_News_Dataset/blob/main/data_processor/preprocess.py) inspected. The Eastern-to-UTC function subtracts four/five hours from naive local time, moving timestamps in the wrong direction. This is a static code finding, not proof that every distributed record used this path. Rebuild timestamp normalization with explicit timezones and reject date-only values for intraday decisions. The [GitHub README](https://github.com/Zdong104/FNSPID_Financial_News_Dataset) announces maintenance cessation and a rights release, while the [dataset card](https://huggingface.co/datasets/Zihan1004/FNSPID) retains noncommercial restrictions. Resolve the conflict before use. Treat it as a candidate requiring audit, not an approved core corpus.

## Salesforce FinDAP

[FinDAP/posttrain.py](https://github.com/SalesforceAIResearch/FinDap/blob/main/FinDAP/posttrain.py) and [approaches/posttrain.py](https://github.com/SalesforceAIResearch/FinDap/blob/main/FinDAP/approaches/posttrain.py) inspected. The dispatcher selects SFT or DPO training and passes separate validation collections. The approach uses TRL trainers, an environment-specific log path and private preparation hooks/monkey-patching. Borrow the experimental comparisons and capability organization; reimplement the minimal recipe on a pinned supported training stack rather than treating this research harness as plug-and-play. Detailed data-mixture reconstruction remains open.

## Qlib

[LightGBM Alpha158 configuration](https://github.com/microsoft/qlib/blob/main/examples/benchmarks/LightGBM/workflow_config_lightgbm_Alpha158.yaml) inspected. It separates fitting, training, validation and testing and includes transaction-cost settings. This example is explicitly configured for the Chinese CSI300 universe and local conventions. Reuse the workflow pattern for a US numerical baseline, not its universe, exchange settings or cost assumptions.

## FinRL

[StockTradingEnv](https://github.com/AI4Finance-Foundation/FinRL/blob/master/finrl/meta/env_stock_trading/env_stocktrading.py) inspected in relevant constructor and buy/sell sections. Useful composable stock environment with explicit percentage costs and portfolio state. It does not establish contract-level options realism, order-book fills or a trained language model. Keep as a later RL baseline/reference and validate observation/action/fill timing before any replay.

## FinMem

[environment.py](https://github.com/pipiku915/FinMem-LLM-StockTrading/blob/main/puppy/environment.py), [memorydb.py](https://github.com/pipiku915/FinMem-LLM-StockTrading/blob/main/puppy/memorydb.py), and relevant [agent.py](https://github.com/pipiku915/FinMem-LLM-StockTrading/blob/main/puppy/agent.py) sections inspected. The environment emits current evidence and a next-date price difference in one tuple. That can be legitimate training feedback but demands isolation from evaluation-time prompts/memory. The memory design offers recency/importance retrieval ideas and uses external embeddings. Adopt only after tracing feedback availability through the caller and enforcing an as-of memory boundary. This inspection does not establish that its reported evaluations leaked.

## OpenBB Yahoo provider

[company_news.py](https://github.com/OpenBB-finance/OpenBB/blob/develop/openbb_platform/providers/yfinance/openbb_yfinance/models/company_news.py) inspected. It calls Ticker.get_news(), normalizes publisher/date/URL fields, and can populate text from a summary. This is a provider abstraction example, not a demonstrated historical full-text backfill. Preserve content_type so summaries cannot silently be labeled article bodies. Prefer a small provider interface to adopting an entire terminal application.

## LEAN options

[OptionMarginModel](https://github.com/QuantConnect/Lean/blob/master/Common/Securities/Option/OptionMarginModel.cs) and [DefaultOptionAssignmentModel](https://github.com/QuantConnect/Lean/blob/master/Common/Securities/Option/DefaultOptionAssignmentModel.cs) inspected. The former is a single-position model, not the whole engine's spread-margin capability. The latter models assignment through configurable near-expiry/deep-ITM checks and an arbitrage estimate; real assignment behavior needs explicit stress scenarios. LEAN is a strong full-engine candidate, but engine code does not supply free historical options data. Audit position-group models and fills before selecting it.

## Optopsy

[datafeeds.py](https://github.com/goldspanlabs/optopsy/blob/main/optopsy/datafeeds.py), [pricing.py](https://github.com/goldspanlabs/optopsy/blob/main/optopsy/pricing.py), and relevant [simulator.py](https://github.com/goldspanlabs/optopsy/blob/main/optopsy/simulator.py) sections inspected. It provides chain normalization, required delta fields and explicit spread-based fills. The pricing code uses standard 100-share units; adjusted deliverables require additional handling. Simulation output includes a realized-trade equity view, so daily unrealized exposure needs independent verification before portfolio conclusions. Useful for strategy screening; not yet selected as the final accounting engine.

## Sparse or unreleased projects

[FinTral repository](https://github.com/UBC-NLP/fintral) showed only a minimal README in the retrieved tree. [FinCon](https://github.com/The-FinAI/FinCon) explicitly describes delayed code release due to commercial API dependencies. Keep as paper references until runnable, licensed components are established. Do not describe either as an implementation we can already adopt.

## Additional implementation checks

FinGPT [utils.py](https://github.com/AI4Finance-Foundation/FinGPT/blob/master/fingpt/FinGPT_Forecaster/utils.py) uses a shuffled train/test fallback when no test split exists and fills prompt label positions with the tokenizer's padding ID rather than the usual ignored-label value. Replace the fallback with chronology/group-aware splits and verify actual loss masking through tokenizer/collator/model before adapting the trainer. These code paths are conditional, not proof that every published run used them.

The options_portfolio_backtester [methodology](https://github.com/lambdaclass/options_portfolio_backtester/blob/master/docs/METHODOLOGY.md), [daily accounting oracle tests](https://github.com/lambdaclass/options_portfolio_backtester/blob/master/tests/oracles/test_daily_exit_accounting.py), and [OptionsDX converter](https://github.com/lambdaclass/options_portfolio_backtester/blob/master/scripts/convert_optionsdx.py) were inspected. Its test design is worth adapting for premium timing, missing quotes and row-order robustness. The converter hardcodes SPX identifiers and zero open interest; it must be generalized for SPY/QQQ/AAPL and preserve missingness rather than treating unknown open interest as zero. We have not run its suite.

An independent local datetime arithmetic check confirms that 08:52 EST corresponds to 13:52 UTC; the FNSPID naive offset expression instead produces 03:52. No downloaded repository code or corpus was executed for this check.

news-please [Common Crawl example](https://github.com/fhamborg/news-please/blob/master/newsplease/examples/commoncrawl.py) and [crawler](https://github.com/fhamborg/news-please/blob/master/newsplease/crawler/commoncrawl_crawler.py) were inspected. They are useful extraction references, but the workflow downloads WARC files and filters articles; a publisher filter does not imply Yahoo-only network retrieval. Prefer selected indexed records or audited existing subsets for the initial low-cost pilot.

## Financial reasoning generation and repository identity

Fino1 [CoT_build.py](https://github.com/The-FinAI/Fino1/blob/main/CoT_build.py) prompt sections separate generation and reference-answer checking and prescribe a verbose reasoning format. Borrow answer verification, not mandatory verbosity; full trainer/data flow remains unreviewed. The Fin-o1 model card distinguishes its Qwen3-based generation from older Fino1 checkpoints and lists research access/use conditions.

The current [Trading-R1 README](https://github.com/TauricResearch/Trading-R1) describes a terminal requiring account/API setup. Its association with a training paper is not proof that the paper's training code and data are available in current main. Record artifact identity and pin a revision before making reuse claims.

## Open post-training implementation references

Ai2 [open_instruct/finetune.py](https://github.com/allenai/open-instruct/blob/main/open_instruct/finetune.py) dataset-loading and model-loading sections were inspected. They expose mixture/split/transformation/cache settings, model revision handling and a QLoRA path. The later shuffle is within the selected training collection; it is not evidence of a random historical train/test split. Borrow explicit manifests and pinning; the complete trainer and distributed recipe are not audited.

TRL [grpo_trainer.py](https://github.com/huggingface/trl/blob/main/trl/trainer/grpo_trainer.py) advantage calculation and loss reduction sections were inspected. Group/batch/no reward scaling and several token/sequence reductions are distinct code paths. Unscorable rewards have explicit handling. A trainer class name alone does not identify the mathematical objective. Pin the release and record options; verify masks and reduction against independent hand calculations before a financial-reward experiment. No trainer executed.

The [AlphaBet README](https://github.com/AlphaBet-Agent/AlphaBet) documents dated forecast grouping, reward-normalization ablations and cluster dependencies. Its environment/training trees were inaccessible through the research tool, so no implementation audit is claimed. Treat it as a method reference and adapt minimal components only after code-level qualification.

## Further qualification: financial training artifacts

The current [Fin-R1 root](https://github.com/SUFE-AIFLM-Lab/Fin-R1) exposes documentation, images and a technical report in the retrieved listing, not a verified local trainer. The [Fino1 root](https://github.com/The-FinAI/Fino1) exposes generation/query/processing files and points to external SFT/GRPO implementations. Their methodology descriptions do not by themselves identify a reproducible exact training run. The inspected [query_llm.py](https://github.com/The-FinAI/Fino1/blob/main/query_llm.py) is an API evaluation client; it does not establish the financial reward implementation. Preserve paper generation, released checkpoint and current code identities separately.

The [FinDAP v3 appendix](https://arxiv.org/html/2501.04961v3) clarifies joint CPT/instruction mixtures, two sequential quality groups and a preference objective with an additional likelihood term. Some recipe details are embedded as figures/tables not fully rendered in the text view; exact hyperparameters/mixture reconstruction remains incomplete. Do not claim we reproduced its complete recipe.

[FinLoRA](https://github.com/Open-Finance-Lab/FinLoRA) is a newly reviewed task-adaptation comparison, not yet a code audit. Its current README names OpenMDW-1.0; inspect exact license and per-dataset conditions before reuse. No trainer or results were run.

## Calculation tools and independent checks

QuantLib [americanoption.cpp](https://github.com/lballabio/QuantLib/blob/master/test-suite/americanoption.cpp) testFdGreeks sections were inspected. They compare American-option delta/gamma with spot-perturbation estimates under specified model inputs. Theta checking is commented out in that inspected helper, so do not claim this test validates every Greek. Borrow independent bump/check patterns and explicit conventions; no C++ test ran and no market-price fit was established.

The published [vollib 1.0.7 Black-Scholes Greek source](https://vollib.org/documentation/1.0.7/_modules/vollib/black_scholes/greeks/analytical.html) explicitly scales vega/rho by 0.01 and theta by 1/365. This creates a concrete unit-conversion requirement for tool outputs and labels. It is a European model calculation under its assumptions; it is not a general American/dividend pricing engine or a guarantee of executable option prices. Pin exact library lineage/version before implementation; earlier py_vollib raw URLs failed while these published docs were readable.

## Yahoo embedding-regression loader follow-up

[when_dimensionality_hurts/data_loaders.py](https://github.com/FelixDrinkall/when_dimensionality_hurts/blob/main/data_loaders.py) constructor/filter/getitem/from_data paths were inspected. In the file constructor, sentiment/emotion arrays are built before filtering; filtered text/targets can consequently be paired with pre-filter auxiliary rows when exclusions occur. The from_data factory instead creates those arrays after filtering, so this is path-specific, not evidence every run is affected.

The loader maps missing ticker targets to zero tensors without an accompanying mask in the inspected item output, and maps every classification value other than literal Up to zero. Trace downstream loss handling before adoption; main/utils were inaccessible, so this does not establish how published losses treated those values. Require typed missingness, explicit label vocabularies and stable record-ID alignment. No repository training code ran.

## FinMem: caller trace narrows the earlier concern

The inspected [agent.py](https://github.com/pipiku915/FinMem-LLM-StockTrading/blob/main/puppy/agent.py) step explicitly sets the future record to None in Test mode; its Test reflection call omits future_record. This rules out that direct tuple-to-test-prompt path in the inspected code. Train mode uses future-directed reflection/actions. Memory checkpoint provenance and train/test timing still require validation. [portfolio.py](https://github.com/pipiku915/FinMem-LLM-StockTrading/blob/main/puppy/portfolio.py) feedback uses accumulated prices/holdings; it is a simple share-feedback mechanism, not a full costs/options/cash engine. No run or performance replication occurred.

## StockBench: scoped engine inspection

Current [engine.py](https://github.com/ChenYXxxx/stockbench/blob/main/stockbench/backtest/engine.py), [datasets.py](https://github.com/ChenYXxxx/stockbench/blob/main/stockbench/backtest/datasets.py), [slippage.py](https://github.com/ChenYXxxx/stockbench/blob/main/stockbench/backtest/slippage.py) and [config](https://github.com/ChenYXxxx/stockbench/blob/main/config.yaml) sections were inspected. Orders use open-price matching; the inspected mark_map also uses opens, despite comments mentioning closes. Thus merely seeing close_px loaded is not evidence that closes reached that context.

Missing current opens can fall back to prior prices that remain in the order-fill map. Treat that as a fill-validity issue requiring a missing-bar oracle before reuse. Reconcile the configured adjusted bars with explicit split/share and dividend handling to prevent double counting; provider adjustment semantics remain unverified. Dividend date fallbacks include declaration dates, which are not interchangeable with entitlement/payment dates. Slippage supports explicit buy/sell bps but defaults to zero unless configured. Do not infer the paper's exact costs from those defaults. No strategy prompt trace, pinned historical run or return replication is complete.

## FinSearchComp evaluator qualification

The current [finsearchcomp/eval/eval.py](https://github.com/randomtutu/FinSearchComp/blob/main/finsearchcomp/eval/eval.py) parser, snapshot refresh and aggregation sections were inspected. The parser expects fenced JSON with nested answer_score[0][0]; require an actual judge/schema handshake before use, rather than assuming a scalar score works. Parse errors return a large negative sentinel that enters the aggregate, and empty responses are skipped. Separate evaluator failure from model score and report requested-case coverage.

In the inspected process_file, non-TS accumulators are initialized but not updated, leaving its main accuracy field at zero while original_accuracy uses the total accumulator. This is a specific static aggregation finding, not a claim about every published leaderboard run. T1 ground truth refreshes against today's snapshots; freeze matching observation/answer times for a reproducible comparison. No evaluation/API calls ran.

## TradeTheEvent: event tasks versus return assumptions

[run_backtest.py](https://github.com/Zhihan1996/TradeTheEvent/blob/main/run_backtest.py) exposes event categories and fixed positive/negative mappings, including Guidance Change as positive. Reuse event detection ideas, not that mapping as universal financial truth. The buy_pub_same_time option filters publication/start-time equality; it does not establish achievable post-publication latency or fills. Sequential reporting includes a commission parameter; end and best-price diagnostic policies must stay distinct. Precomputed label construction and timing remain to audit. No returns were reproduced.

## FinChain evaluator: qualified reference, not a ready financial oracle

Static inspection of [evaluate_predictions.py](https://raw.githubusercontent.com/mbzuai-nlp/finchain/main/chaineval/evaluate_predictions.py) found unsigned numeric extraction: minus signs and percentage units are not preserved by `parse_numeric_value`. Final relative tolerance is 5%; intermediate tolerance 15%. Missing numbers permit text-based alignment. Semantic trace similarity therefore cannot certify correct financial arithmetic. No imported code ran. Before adoption, challenge negative P&L, decimal/percent/basis-point equivalence, zero, multiple numbers, malformed outputs and distinct valid solutions. Use explicit unit-aware fields and independent calculations for our primary mechanics score.

[aggregate.py](https://raw.githubusercontent.com/mbzuai-nlp/finchain/main/chaineval/aggregate.py) averages per-item means and per-item standard deviations for display. An average within-item standard deviation is not a confidence interval for the suite mean; retain the intended aggregation and cluster-level uncertainty separately. No published leaderboard result has been reproduced or invalidated here.

## Equity reconstruction interfaces

[sp500-data compute_adjusted.py](https://raw.githubusercontent.com/Johnbrick123/sp500-data/main/compute_adjusted.py): selected paths differentiate provider adjustment bases, log overrides, reconstruct spin-offs and carry selected halted member days. The file's opening dividend formula is stale relative to its current implementation, which uses a total-return-style factor for positive distributions. Return reconstruction and executable fills require distinct tests. An inconsistent-distribution heuristic can drop a distribution; independently adjudicate such changes instead of trusting a smooth chart. No asset or code was executed; the full pipeline was not audited.

[Vintage pit.py](https://raw.githubusercontent.com/RezaSoleymanifar/vintage/main/src/vintage/pit.py): the inspected path undoes provider split adjustments and reapplies actions through `as_of`. It labels resulting rows `AS_FILED` and `known_at` equal to the original bar date. That metadata needs qualification: a historical level adjusted using a later action is a derived value available on the later reconstruction basis, not necessarily a level known on the original bar date. Date-only action filters also cannot enforce an intraday information boundary or capture subsequent provider corrections. Do not adopt these labels as proof of historical availability. No runtime integration was traced.

## NeMo Gym Finance SEC Search: temporal and grader interface

The [configuration](https://github.com/NVIDIA-NeMo/Gym/blob/main/resources_servers/finance_sec_search/configs/finance_sec_search.yaml) marks the environment `verified: false`; public release is not our verification. The [README](https://raw.githubusercontent.com/NVIDIA-NeMo/Gym/main/resources_servers/finance_sec_search/README.md) documents separate global and per-row date settings and different train/eval defaults. Freeze these explicitly for historical work; fresh live retrieval is not our default historical evaluation mode.

Selected [app.py](https://raw.githubusercontent.com/NVIDIA-NeMo/Gym/main/resources_servers/finance_sec_search/app.py) paths cap dated searches when enabled. The inspected `parse_html_page` path accepts a URL and reads content without a corresponding date/availability guard. Restrict fetches to qualified snapshot IDs or verify each accession/version before content becomes visible; search filtering alone is insufficient. No exploit was executed.

The [judge template](https://raw.githubusercontent.com/NVIDIA-NeMo/Gym/main/resources_servers/finance_sec_search/prompt_templates/finance_sec_search_judge.yaml) infers filing consultation from specific figures/disclosures and treats GOLD as authoritative. Such output can also come from memory or a wrong reference. Our grounding grade needs receipts, source-span checks and a key challenge path. Its Q1-to-Jan–March equivalence example also needs fiscal-calendar qualification. No grader/model run occurred.

## TA-Lib indicator-version qualification

Official [release notes](https://github.com/TA-Lib/ta-lib/releases) identify a flat-input RSI convention change in v0.8.3 and an EMA seed option in v0.8.4. The inspected [RSI implementation](https://github.com/TA-Lib/ta-lib/blob/main/src/ta_func/ta_RSI.c) uses Wilder-style smoothing and returns 50 when total smoothed gain plus loss is zero in its current path. Pin core and wrapper versions, settings and warmup; no package was run. Newly generated labels must not silently mix conventions with older benchmark keys.

## FinanceReasoning comparator and execution contract

Selected [evaluation_utils.py](https://raw.githubusercontent.com/BUPT-Reasoning-Lab/FinanceReasoning/master/utils/evaluation_utils.py) uses 0.2% relative tolerance, which becomes exact matching at a zero reference. It strips percentage markers and magnitude words without rescaling, takes the first item of lists/tuples, and calls Python `eval` during normalization. Those conventions depend on already-normalized answers; they are not a general financial unit-equivalence checker. Retain malformed/multiple-answer cases and explicit typed units in our wrapper. No imported code ran.

The inspected [evaluation.py](https://github.com/BUPT-Reasoning-Lab/FinanceReasoning/blob/master/evaluation.py) executes generated code in a child process with a timeout. That bounds elapsed execution but is not filesystem/network isolation. Our calculation environment must enforce the frozen evidence/tool boundary independently, with no access to answer stores. This is an adoption requirement, not a claim about the paper's reported accuracy.

## QFBench American-option task: oracle quality before reuse

The [instruction](https://raw.githubusercontent.com/QF-Bench/QuantitativeFinance-Bench/main/tasks/american-option-fd-new/instruction.md) asks for the largest node whose value equals payoff. At maturity that also includes zero-payoff out-of-money nodes, so the exercise-region definition needs clarification before using its strike-level boundary key. Restrict the economically exercisable region explicitly; do not punish a model for an ambiguous contract.

The [convergence tests](https://raw.githubusercontent.com/QF-Bench/QuantitativeFinance-Bench/main/tasks/american-option-fd-new/tests/test_outputs.py) compute a Richardson estimate from two prices, then test a ratio relative to that same estimate. For distinct coarse/fine values this ratio is algebraically four. It verifies formula consistency, not actual second-order convergence. Use at least a third independent grid and a qualified numerical reference; nonsmooth payoffs/dividend jumps also require convergence care. No task suite ran; one original exact-fraction identity was checked locally.

## arch: multiple-comparison statistic and version boundary

Read selected [SPA constructor/compute paths](https://raw.githubusercontent.com/bashtage/arch/main/arch/bootstrap/multiple_comparison.py), not the full package. The inspected main version forms benchmark loss minus model loss, then compares maxima with bootstrap statistics. Positive differences therefore favor candidates. It validates finite arrays, warns about constant differential columns and defaults the block size to integer sqrt(T). These are implementation observations, not reasons to accept that block length for our dependent data. No code ran.

The [7.2.0 rendered example](https://arch.readthedocs.io/en/latest/multiple-comparison/multiple-comparison_examples.html) displays a no-superior-model null using max expected candidate loss, which does not express the usual all-candidates restriction for smaller-is-better losses. Its prose also describes p-values as the probability the null is true. Do not copy those formulations. Our contract is no positive expected benchmark-minus-candidate advantage for any candidate; verify the pinned implementation against primary statistical references. Current main and rendered documentation are different version surfaces.

## Additional archive clients: data boundaries

[Defeat Beta news.py](https://raw.githubusercontent.com/defeat-beta/defeatbeta-api/main/defeatbeta_api/data/news.py) separates metadata listing from UUID/ticker body access and documents repeated stories across tickers. Selected [transcripts.py](https://raw.githubusercontent.com/defeat-beta/defeatbeta-api/main/defeatbeta_api/data/transcripts.py) methods retrieve by ticker/fiscal period; separate AI-analysis methods send content to a configured LLM. Neither selected retrieval interface accepts a decision cutoff. Add availability enforcement outside these convenience methods. This is a scoped static review, not a complete SQL/cache or original extraction audit. No code or query ran.

The [Reuters mirror reader](https://raw.githubusercontent.com/mike0sv/Reuters-full-data-set/master/read.py) directly calls pickle.load on daily files and prints timestamp/title/link. That is not a full-body parser. If this optional index is ever needed, qualify provenance and a controlled conversion path before deserialization; no serialized payload was opened during research.

## yfinance: adjustment semantics and lost missingness

Selected [utils.py](https://raw.githubusercontent.com/ranaroussi/yfinance/main/yfinance/utils.py) shows auto_adjust multiplying O/H/L by Adj Close/Close and replacing Close with Adj Close. back_adjust also scales O/H/L but retains the supplied Close. Do not treat that result as a homogeneous as-traded OHLC candle. Original arithmetic example: O/H/L/C=100/110/90/105 with Adj Close=52.5 gives back-adjusted O/H/L=50/55/45 while Close remains 105. A generic high>=close check would fail because the representation mixes these bases. This is a caller-semantics warning, not a reproduced Yahoo observation or a claim that every adjustment use leaks.

The inspected [history.py](https://raw.githubusercontent.com/ranaroussi/yfinance/main/yfinance/scrapers/history.py) defaults auto_adjust=True, gives it precedence over back_adjust, and fills missing Volume with zero before integer conversion. `keepna` does not undo that conversion. Preserve upstream missingness before such a transformation if volume quality matters. Turning auto_adjust off only disables this client transformation; it does not prove that provider-supplied prices are original historical units. No package, quote request or repair routine ran; main remains unpinned.

## Revision follow-up

FinChain's evaluator was re-opened at immutable revision [146eaa8225bf867fe7386c2d4727b59e03170235](https://raw.githubusercontent.com/mbzuai-nlp/finchain/146eaa8225bf867fe7386c2d4727b59e03170235/chaineval/evaluate_predictions.py); unsigned numeric parsing and 5/15-percent tolerance settings are present there. This narrows the earlier changing-main review to a reproducible file reference, without auditing every template.

GitHub commit API probes for NeMo Gym, FinChain and arch were inaccessible through the research tool. HTML history exposed candidate revisions, but NeMo's candidate immutable finance file was inaccessible; do not retroactively label the earlier main-path review pinned. Defeat Beta's current dataset commit is [092dd5a18a82286196e6badb4d884182a59b1ea7](https://huggingface.co/datasets/defeatbeta/yahoo-finance-data/commit/092dd5a18a82286196e6badb4d884182a59b1ea7), with a compacted zero-parent history. Its pinned spec page was inaccessible, so revalidate the spec/files against this revision before acquisition. The observed current update metadata is not an archive of past available versions.

## AlphaQuanter: explicit reward and integration boundaries

The inspected [my_reward_fn.py](https://raw.githubusercontent.com/horizon-llm/AlphaQuanter/main/verl/recipe/langgraph_agent/stock_trading/my_reward_fn.py) parses the last BUY/SELL/HOLD tag and compares it with a ground_truth threshold of 1.5. Its final score is five times an action-class result plus format and tool components; establish ground_truth units before reuse. It rewards a preferred pre-tool token-length range and checks call count, repeated calls and named tools. These proxies can improve while economic/probability quality does not. A future curr_date receives a penalty here, after generation; a reward penalty does not prevent the observation from being read. No code ran.

The [selected trader.py tools](https://raw.githubusercontent.com/horizon-llm/AlphaQuanter/main/verl/recipe/langgraph_agent/stock_trading/trader.py) filter local data by the caller's curr_date rather than an independent task cutoff in the inspected paths. The Reddit helper ranks by stored upvotes, whose original observation time is unverified. Enforce our gateway before retrieval and qualify metadata snapshots. A direct end-of-file read confirms TraderReactAgentLoop exists and registers the tools referenced by agent.yaml. The web text-find returned no match despite its presence; that failed search must not be treated as evidence of missing implementation. Full integration remains unexecuted.

The [launcher](https://raw.githubusercontent.com/horizon-llm/AlphaQuanter/main/verl/recipe/langgraph_agent/stock_trading/run.sh) uses GRPO despite the broad PPO-trainer description, expects local data/model paths, and supplies test.parquet as validation data. That naming alone does not prove final-test misuse, but our ownership must be explicit. It is an eight-GPU reference, not a local resource estimate. The converter uses a fixed five-stock list; no code, collected data or performance was reproduced.
# Equity lifecycle follow-up: scoped reads, not executed

**pitindex, current master.** Inspected [runtime](https://raw.githubusercontent.com/arielNacamulli/pitindex/master/pitindex/_api.py) and [loader](https://raw.githubusercontent.com/arielNacamulli/pitindex/master/pitindex/_loader.py). Membership replays dated events from a seed and rejects pre-seed queries. `to_frame` attaches the current roster's CIK/GICS/name where available, so historical membership does not make those attributes contemporaneous. Datetime input is reduced to a date; this is an end-of-day interface, not an intraday information clock. Events are sorted removal before addition on the same day. Loader precedence is per file: an existing user-cache file overrides the bundled counterpart, allowing mixed origins unless all actual inputs are frozen. No runtime, full builder, historical correctness test or immutable commit was qualified. Disposition: audit concepts; independently qualify dates, identities and enrichment before replay.

**royelee/delist-detection, current main.** Inspected [event helper](https://raw.githubusercontent.com/royelee/delist-detection/main/src/delist_detection/handling/handling.py). Its training helper assigns -100% for compliance failure, default -90% for liquidation, -50% for unknown, and zero merger return when payout is missing. These are assumptions, not measured terminal returns. Missing dates cause training exclusion, while the backtest helper substitutes today's date. The merger implementation returns the supplied/default payout; do not inherit its stale docstring's cap wording. The module explicitly distinguishes its own policies from a separate firm-month value rule; CSV/adapter paths therefore cannot be characterized solely by these helper findings. Follow exact call sites before integration. No execution or broad coverage validation. Disposition: potentially useful evidence discovery; unqualified defaults cannot supply gold forecast labels or realized execution cash flows.

**Other artifact depth.** OpenSourceAP's [builder README](https://raw.githubusercontent.com/OpenSourceAP/CrossSection/master/README.md) separates free released outputs from WRDS-dependent reconstruction. No signal formula implementation ran. Stock-Data's [README](https://raw.githubusercontent.com/TylerJForstrom/Stock-Data/main/README.md) is a design lead only; its archive boundary and period-level dividends need artifact checks. YLiu95's [provenance file](https://raw.githubusercontent.com/YLiu95/delisted-equity-data/main/SOURCES.md) narrows its US coverage to an upstream subset plus notable curated earlier cases. It does not establish an exhaustive universe.

# Broadcast-caption extraction: selected source only

Inspected notnews/archive_news_cc [identifiers.py](https://raw.githubusercontent.com/notnews/archive_news_cc/master/src/archive_news_cc/identifiers.py) and [parse.py](https://raw.githubusercontent.com/notnews/archive_news_cc/master/src/archive_news_cc/parse.py) on master. Identifier discovery separates air-date bounds from archive `publicdate` and records query/fetch time, with an optional local result limit. Caption parsing joins selected HTML snippet text into a single string; the returned record does not preserve each snippet's offset. Promoted metadata and extra fields do not repair that lost association. This is a whole-item corpus representation, not a qualified intraday event stream. A space join also does not itself reconstruct speaker attribution, trustworthy punctuation or correct numbers. Keep raw segmentation and provenance if adapting it.

The tree and independently cached source views can reflect different revisions; pin one actual commit and verify imports before use. No installation, parser execution, deposit retrieval or caption quality/completeness test occurred. Reuse query/provenance ideas conditionally, not reported archive size as proven financial coverage.


## Book companions: useful teaching references, separate replay qualification

**Palomar pob**, pinned at [917b9fc5e9b716f66c0ef108094a6a042fc79b47](https://github.com/dppalomar/pob/tree/917b9fc5e9b716f66c0ef108094a6a042fc79b47). In [data_raw/SP500.R](https://github.com/dppalomar/pob/blob/917b9fc5e9b716f66c0ef108094a6a042fc79b47/data_raw/SP500.R), the builder imports `SP500_Bloomberg` from `portfolioBacktestData` and retains only columns without any missing observation across the selected full period. Early eligibility therefore depends on later missingness; do not use the resulting panel as an unbiased historical trading universe. The [R dataset documentation](https://github.com/dppalomar/pob/blob/917b9fc5e9b716f66c0ef108094a6a042fc79b47/R/SP500_2015to2020.R) instead describes Yahoo-derived, imputeFin-cleaned, split/dividend-adjusted prices. The inspected files do not establish which upstream/cleaning path produced the committed payload. Reconcile lineage before acquisition. No data binary, package or notebook ran. This limits the sample panel's replay use; it does not invalidate the book's conceptual teaching.

**ISLP labs**, author-linked stable branch pinned at [5d793a33a8d5025181439b8d0f193c37c69ee20a](https://github.com/intro-stat-learning/ISLP_labs/tree/5d793a33a8d5025181439b8d0f193c37c69ee20a). [Chapter 5 source](https://github.com/intro-stat-learning/ISLP_labs/blob/5d793a33a8d5025181439b8d0f193c37c69ee20a/Ch05-resample-lab.Rmd) illustrates random `train_test_split` and shuffled `KFold` on the Auto dataset. These are educational IID-style examples, not a flaw in a claimed financial backtest. Adapt the procedure to our actual time/label intervals rather than copying shuffled splits into market forecasting. The README points to versioned lab releases; exact dependencies and data terms remain separate. No lab executed or dataset downloaded.

**portfolioBacktest upstream follow-up**, pinned at [1bbc50bde28c0c8fb43e21cb7ef603e33cb62458](https://github.com/dppalomar/portfolioBacktest/tree/1bbc50bde28c0c8fb43e21cb7ef603e33cb62458). In [stockDataDownload.R](https://github.com/dppalomar/portfolioBacktest/blob/1bbc50bde28c0c8fb43e21cb7ef603e33cb62458/R/stockDataDownload.R), `rm_stocks_with_na=TRUE` defaults to dropping a symbol if adjusted prices acquire missing values after observations have begun. Applied to a full replay period, that makes early universe inclusion depend on later missingness. Download failures are reported by messages and omitted from the returned price objects; persist an explicit requested/received/rejected manifest rather than treating only returned symbols as the intended historical universe. The official vignette puts survivorship-safe universe selection on the user. The separately guessed public `dppalomar/portfolioBacktestData` API route returned 404; that is not proof the package/data never existed or that the committed pob payload's lineage is resolved. No engine, downloader or external R code ran.

## Jansen book workflow: selected documentation, not implementation audit

The [author repository](https://github.com/stefan-jansen/machine-learning-for-trading/tree/9f1f645aef3c8c93cadb495246f9769556d31c66) now describes third-edition code. Second edition is a separate branch, inspected revision `f652d79ab2f137d75d554af2cc437a5512b16069`; do not mix them. Current-main selected case-study READMEs were read; notebooks and engines were not executed or fully reviewed.

The [equity/options-analytics README](https://github.com/stefan-jansen/machine-learning-for-trading/blob/9f1f645aef3c8c93cadb495246f9769556d31c66/case_studies/sp500_equity_option_analytics/README.md) discloses an earlier-lineage holdout observation. Preserve that disclosure before calling the period untouched. Its one-day feature lag and next-session execution are declared conventions requiring code/data verification. It describes a shipped equity sample with author-stated AlgoSeek permission, distinct from the options surface.

The [options README](https://github.com/stefan-jansen/machine-learning-for-trading/blob/9f1f645aef3c8c93cadb495246f9769556d31c66/case_studies/sp500_options/README.md) uses hold-to-expiry option returns and explicitly separates hedge/option costs from generic equity notional-bps charges. It states missing licensed input data fails at the loader. Qualify actual accounting, settlement/exercise, fills, label intervals and dependencies before any engine comparison. The existence of the chapter/code and stored artifacts is not reproduced alpha or a local-resource estimate. No data binary, package or notebook was acquired/run.

### Jansen options implementation: narrower than a contract-faithful account replay

Selected paths in [_htm_backtest.py](https://github.com/stefan-jansen/machine-learning-for-trading/blob/9f1f645aef3c8c93cadb495246f9769556d31c66/case_studies/sp500_options/_htm_backtest.py) were then actually read at the same immutable revision. The implementation declares expiry cash-intrinsic settlement and, for a disappearing contract, a buy-to-close on its first unquoted session using the prior option mark/ask. The liquidation builder joins the last marked quote onto a later session and explicitly carries a prior underlying mark if no current value exists. These are disclosed modeling assumptions, not observed executable fills at that later time.

Keep such valuation/return-construction fallbacks distinct from our fill-permission rules. A missing quote does not prove a buyback was possible at the prior ask. Likewise, cash-intrinsic expiry accounting can represent an economic approximation under stated assumptions; it does not implement every American-exercise, physical-delivery, corporate-action or broker-processing consequence. The selected portfolio aggregation combines premium-normalized cohort P&L with `1/n_roll` weights; do not label that a fully collateralized account ROI without qualifying the capital/margin/financing model. Reuse explicit cost decomposition, source identity and diagnostics after review; do not adopt the entire research return path as a paper-broker oracle. No code or source dataset ran.


## Forecast scoring reference: static convention check

The official [scoringutils source](https://github.com/epiforecasts/scoringutils/blob/ef0293c965bb05a0c263695b2e6c179b3a5929e3/R/metrics-quantile.R) was inspected at revision `ef0293c965bb05a0c263695b2e6c179b3a5929e3`. Its WIS defaults use interval weighting and count the median once; its quantile score includes a factor of two relative to pinball loss. These conventions agree with the local forecast contract under its declared symmetric quantile grid and weighting. This was a static source review, not an independently executed R cross-check. External runtime comparison remains pending. The inspected DESCRIPTION declares MIT + file LICENSE; repository metadata alone is not the license evidence.

## ChronoGPT inference integration: pinned vintage is not automatically pinned loading

Inspected [LinyingLyu/ChronoGPT](https://github.com/LinyingLyu/ChronoGPT/tree/2c3bc01ddaf409a6c69932fe6a1b6aaf64d54fb0), selected two Python files, without executing them. In `ChronoGPT_instruct.py` lines 290–295 and `ChronoGPT_inference.py` lines 226–231, the custom `from_pretrained` accepts `**kwargs` but its two `hf_hub_download` calls do not forward a revision. Passing `revision=...` to this wrapper therefore does not itself pin the fetched config/weights. An execution adapter must explicitly fetch the approved revision, verify hashes and use matching architecture/config/tokenizer/template; merely recording a revision in our run manifest is insufficient.

The instruction generation loop at lines 32–50 crops each step to the last 1,792 tokens. It does not verify that dates/evidence remain in the effective context. For fair controls, fit every required field within the common context budget and reject silent truncation; do not compare a tiny truncated vintage model with a fully informed modern model and attribute the difference solely to chronological training. The displayed tokenization helper uses a tiktoken-style `allowed_special` argument; match the actual tutorial/tokenizer interface rather than assuming generic AutoModel chat support. This is a loader/inference review, not a training/economic audit. The inspected four-file repository tree has no license file; the separate official model cards declare MIT.

The [saved probe](../access_probes/chronogpt_loader_2026-12-06.json) preserves hashes and selected source locations. No remote code, checkpoint or notebook ran.
