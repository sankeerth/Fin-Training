# Initial model selection

## Proposed first checkpoint

Use [Qwen/Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B) as the first text-only instruction-capable baseline and SFT candidate. Its official card identifies Apache 2.0 licensing and tool/agent capabilities. It is a practical reference checkpoint, not a claim of best current quality or financial superiority. Freeze the exact revision and chat template before any comparison.

The project's immediate inputs can be structured prices, calculated indicators and text. Chart images are an optional later ablation, so visual capability is not a starting requirement. Evaluate thinking mode consistently; fix generation settings and output budget across comparisons.

## Candidate sequence

| Candidate | Purpose | Selection condition |
|---|---|---|
| Qwen3-8B | Initial baseline and first SFT experiment | Default proposal pending task-level baseline |
| [Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B) | Newer same-scale comparison, official card lists Apache 2.0 | Compare text performance and actual training compatibility; multimodal support alone is not a reason to switch |
| Qwen3-8B-Base | Controlled continued-pretraining then SFT branch | Only if domain comprehension errors justify it; reverify card before use |
| [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) | Later capacity comparison | Official post-trained dense card reviewed; select only if measured failures justify scale; no training-fit claim |
| A different model family | Independent comparison | Review current official cards and licenses at selection time |

Do not select a finance-branded checkpoint based only on benchmark marketing. Establish provenance, training data transparency, temporal contamination, licensing and an untuned baseline.

## Adaptation and resources

Try adapter SFT with quantization as the initial training approach. Feasibility depends on actual VRAM, sequence length, batch size, optimizer, kernels and architecture; no fit or runtime guarantee is made. The desktops are separate: their VRAM is not one shared pool. Defer hardware decisions as requested.

Model cards and PEFT documentation reviewed 2026-12-04. No checkpoint downloaded or benchmarked locally. Newer model releases may exist; this is a bounded shortlist rather than an exhaustive leaderboard review.

## Additional diagnostic candidate from repository research

[Salesforce Llama-Fin-8b](https://huggingface.co/Salesforce/Llama-Fin-8b) is linked to FinDAP and its released training/evaluation resources. Its model card carries a CC BY 4.0 tag and a research-use statement referring to original-data obligations. Resolve model/base/data terms and benchmark overlap before use; do not treat that tag as an uncomplicated deployment license. Evaluate as an existing financial-specialist control, while preserving the general instruction model as the initial adaptation experiment. No candidate has been run locally.


[TheFinAI Fin-o1-8B](https://huggingface.co/TheFinAI/Fin-o1-8B) is a particularly useful same-base diagnostic candidate: its card identifies Qwen3-8B plus financial QA SFT/GRPO. The card also requires gated research access and states human-oversight/use conditions despite its Apache tag. Qualify these before use. Compare financial calculations and grounding first; exclude overlapping public benchmarks from evidence of independent improvement. No access form submitted and no weights downloaded.

## Numerical forecasting controls, not replacements for the language model

Keep the financial assistant and numerical forecasters as separately versioned components. First compare historical base rates, random-walk price forecasts, simple momentum/volatility models and a tabular predictor. Then test pretrained time-series tools with the same admissible inputs and origins. An impressive general forecasting benchmark does not establish US stock or options profitability.

| Candidate | Verified public artifact | Project disposition |
|---|---|---|
| [Chronos-2](https://huggingface.co/amazon/chronos-2) | Amazon card: 120M, multivariate/covariate support, quantile output, Apache 2.0 | First optional numerical foundation-model control; card and README reviewed, no inference |
| [TimesFM 2.5](https://huggingface.co/google/timesfm-2.5-200m-pytorch) | Google card: 200M, quantile interface, specified pretraining sources, Apache 2.0 | Independent control; check exact configuration and revision |
| [Moirai 2.0 small](https://huggingface.co/Salesforce/moirai-2.0-R-small) | Salesforce card: 11.4M, quantile forecasting, missing-value information, noncommercial research terms | Research-eligible small control; no trading evidence inferred |
| [FinCast](https://arxiv.org/html/2508.19609v1) | Sydney authors' paper: financial time-series pretraining and held-out series benchmarks; [released repo](https://github.com/vincent05r/FinCast-fts) | Financial-specialist diagnostic; underlying training-period/instrument overlap needs qualification |

The [TimesFM repository](https://github.com/google-research/timesfm) currently advertises 3.0 while distinguishing its terms from checkpoints through 2.5. Preserve exact checkpoint identity. The [Chronos repository](https://github.com/amazon-science/chronos-forecasting) displayed a Chronos-3 announcement dated December 6, 2026 during this December 5 review. This date inconsistency is recorded rather than treating that announcement as an established available baseline. The specific earlier Chronos-2 card is the qualified lead above.

Proposed comparison procedure: freeze a modest set of forecast origins, instrument identities, horizons and outcomes; score each component independently before giving its predictions to the LLM. Compare LLM alone, numerical model alone, and LLM plus frozen numerical output. Add news through a separate controlled branch. Fit any ensemble weights or calibration only on training/validation origins.

For each tool response require origin, actual last observation time, input revision, target definition, horizon in trading sessions, preprocessing, quantile levels and model revision. Past-only covariates must stay past-only. Known-future inputs can include genuinely scheduled calendar facts, not realized CPI or earnings values. Transform prices/returns consistently and report results separately by horizon and regime.

Marginal quantiles at several dates do not define a joint price path: do not turn them directly into barrier-touch, stop-loss or path-dependent options probabilities. A sparse quantile grid also does not uniquely identify an arbitrary event probability. Report a specified interpolation/model assumption or obtain a validated distribution/trajectory method. Physical forecasts do not replace risk-neutral option prices. Compare calibration, proper scores and economic results separately; no numerical model has been downloaded or run.

## Exact checkpoint identity and recipe evidence

The current [Fin-o1-8B card](https://huggingface.co/TheFinAI/Fin-o1-8B) distinguishes it from **Fino1-8B**, the earlier Llama-3.1-based model. These similar names are not interchangeable controls. Its current card reports a GRPO-stage summary from training logs, whereas older indexed text contains placeholder hyperparameters. Use the actual pinned artifact/logs and complete reward implementation before reproducing a recipe; reported training hours without matched hardware/context are not an estimate for our machines. This refines the diagnostic candidate, not our first-model recommendation.

## Refreshed shortlist and selection gate, December 5

Qwen3-8B remains the reproducible provisional control, partly because same-base financial checkpoints help isolate the effect of specialization. This is not a preference for older models over measured improvements. Before the first training run, compare it with Qwen3-4B on the same independently reviewed finance tasks. Qwen3.5-9B is an optional challenger when it could change the selection. Freeze one winner for the first adaptation experiment; do not keep changing the backbone while changing data and objective. If a single initial control must be prepared before comparison, use Qwen3-8B as recorded, then challenge it rather than treating it as the final choice.

The refreshed [Qwen3.5-9B card](https://huggingface.co/Qwen/Qwen3.5-9B) describes a post-trained dense language component with vision encoder and hybrid DeltaNet/attention layers. Its family-level MoE description is not proof that this 9B variant is MoE. Qualify the actual architecture and training stack. [Transformers documents](https://huggingface.co/docs/transformers/model_doc/qwen3_5) the supported model interfaces; a working inference interface alone does not validate a quantized adapter/RL recipe.

A useful independent-family candidate is [Google Gemma 4 E4B IT](https://huggingface.co/google/gemma-4-E4B-it), whose official card lists Apache 2.0 and 4.5B effective parameters, approximately 8B including embeddings. Effective count is not total weight memory or a claim of equal capacity to Qwen3-8B. Its native function-call/thinking/turn conventions differ. Evaluate text inputs first; multimodality alone is not an advantage for our initial structured-data task. This is a later control after the first model's pipeline, not an instruction to train three models simultaneously.

[Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) now gives a concrete larger dense candidate from an official Apache-tagged post-trained card. It remains conditional on measured capacity limits and later execution feasibility. Do not infer that a model's advertised long context is an affordable or accurate training window. No new weights, packages or benchmarks were acquired.

Selection scorecard: critical mechanics/timing failures; per-capability accuracy and grounded explanation review; structured/tool reliability; inference-budget sensitivity; retention behavior; and reproducibility/adapter support. Forecasting needs its own target-specific tests and numerical controls. Do not combine these into an opaque popularity/leaderboard rank. Pin revision, tokenizer/template, thinking mode, precision/quantization, tool schema, evidence and output budgets. Compare untouched and adapted models under the same conditions.

Terminology: untouched/untuned baseline here means an existing general instruction/post-trained checkpoint before our finance adaptation. A checkpoint explicitly named Base or PT is a pretrained model requiring a different instruction-training comparison. Starting from open pretrained weights is distinct from training an entire foundation model from scratch.

## December 6 numerical-control qualification: Chronos-3

The earlier December 5 note about a next-day announcement is historical. Official README now names a December 6 release, and small/base cards are public and ungated. [Saved metadata](../07_research/access_probes/chronos3_qualification_2026-12-06.json) pins repository `e92ce1f306e69c4a2f734057178dc33b7d11e218`, [base card](https://huggingface.co/amazon/chronos-3-base/blob/82143e8cca0640097599f53020829e66423e1f20/README.md) and the source-list document. It reports Apache 2.0, quantile and aggregate forecast interfaces and a January 15, 2025 training cutoff. These are published metadata/claims, not an independent data audit or our forecasting result.

Add it as a challenge to Chronos-2 under E006/E009, without changing the financial instruction-backbone plan. Compare identical inputs, forecast origins, target units, quantile grid, missingness and scoring; report native-extra outputs separately. Do not confound a newer numerical checkpoint with added text or extra teacher compute. The stated cutoff suggests a post-cutoff evaluation slice to qualify, but the LLM/translator has its own knowledge/training cutoff and the joint system still needs contamination controls.

Optional text steering is a separate ablation: freeze the translator, original as-of documents, statement schema and all costs; then compare with the same numerical model without text. The example uses an external Bedrock LLM and credentials. No service call, install or spend occurred. Scheduled calendar facts may be known-future inputs; realized CPI, earnings or future returns must not be supplied before release. Teacher-generated confident forecasts are not scheduled facts.

The native aggregate head can be investigated for sum/max/min of the **defined target series**. Maximum daily close is not maximum intraday high or arbitrary barrier-touch probability. Even direct aggregate quantiles do not establish a full joint path distribution, stop-fill mechanics or option-return distribution. Preserve earlier marginal-quantile limitations and qualify target-specific calibration. Provider claims of general benchmark improvements do not select a finance winner.

## Review correction: active model sequence, timelines and memory

The [ordered runbook](../01_strategy/roadmap.md) governs execution. Only untuned comparisons are active initially. Add [Qwen3-4B](https://huggingface.co/Qwen/Qwen3-4B) as the smaller same-family inference challenger to Qwen3-8B; its official card declares a 4.0B post-trained model and Apache 2.0. Keep Qwen3.5-9B as an optional challenger if the result could change selection, not a requirement to train several models. Choose the smallest candidate meeting predeclared quality/critical-error/latency criteria within an agreed loss margin. Wide uncertainty means inconclusive, not equivalent. Lock the chosen revision before final testing.

The December 6 [metadata/card probe](../07_research/access_probes/model_timelines_2026-12-06.json) inspected only official metadata and README bytes, not weights. No explicit knowledge-cutoff line was found in the three pinned cards; absence of that line does not establish the absence of later exposure.

| Component | Inspected revision / identity | Advertised base cutoff | Instruction/teacher exposure | Project freeze and test status |
|---|---|---|---|---|
| Qwen3-4B | `1cfa9a7208912126459214e8b04321603b3df60c` | Unknown from inspected card | Unknown; card says pretraining and post-training | Not run; no project freeze |
| Qwen3-8B | `b968826d9c46dd6066d109eabc6255188de91218` | Unknown from inspected card | Unknown; card says pretraining and post-training | Not run; no project freeze |
| Qwen3.5-9B | `c202236235762e1c871ad0ccb60c8ee5ba337b9a` | Unknown from inspected card | Not established by this probe | Optional; not run |
| Chronos-3 control | Earlier pinned card in access probes | Provider claims 2025-01-15 | Text translator has its own unresolved exposure | Parked until numerical controls needed |
| Numerical pilot estimator/calibrator | Exact implementation/configuration pending | Fit-window end must be registered | No future labels in fitting/tuning | Must fill before pilot |
| Training-data teacher | Not selected; no calls | Must qualify exact artifact | Must obey evidence/time boundary; no outcome-conditioned rationales | Not needed for untuned pilot |
| Stronger inference reference | Candidate such as already-shortlisted Qwen3.8-27B; not selected | Must qualify | Must qualify | Optional capacity diagnostic, not ground truth |

For each actual run additionally record decision cutoffs, last input availability, label maturity/resolution, source data freeze, model/adapter hash, teacher/calibrator lineage and final test date. An unknown-history current model on old financial events yields retrospective diagnostics, even with correctly dated retrieval. Historical data caps apply to teacher inputs, generated supervision, transforms and tuning, not only the student text file. Refitting after evaluation creates a new version and a new forward evidence record.

### Illustrative storage floors, not measured fit

Decimal GB below use exact bytes-per-parameter assumptions. Actual architecture, quantization metadata, optimizer, master weights, activations, context, batch size, cache, kernels and temporary buffers change the result. Separate desktops do not pool VRAM. No new hardware configuration is requested during strategy design.

| Illustrative parameter count | BF16 weights only (2 bytes) | Raw 4-bit weights only (0.5 bytes) | Full update: weights + gradients + two FP32 moments (12 bytes) | With additional FP32 master copy (16 bytes total) |
|---|---:|---:|---:|---:|
| 4.0B | 8.0 GB | 2.0 GB | 48.0 GB | 64.0 GB |
| 8.2B | 16.4 GB | 4.1 GB | 98.4 GB | 131.2 GB |
| 9.0B nominal | 18.0 GB | 4.5 GB | 108.0 GB | 144.0 GB |
| 27B nominal | 54.0 GB | 13.5 GB | 324.0 GB | 432.0 GB |

These are parameter-state arithmetic, not a universal optimizer allocation recipe. Raw 4-bit size excludes scales/zeros and layers left at higher precision. Adapter training keeps the base frozen but adds adapter states and activations; it is the proposed first path, with actual fit measured later at the intended context. Do not claim that an 8B full update fits a nominal 96 GB ceiling, or that adapter training automatically fits. A larger inference reference need not be trained.

## Targeted follow-up: optional dated controls

New source records S247–S250 address the historical-memory gap rather than expand the first training shortlist. [DatedGPT](https://huggingface.co/datedgpt) has public sampled base/instruction cards and year-organized DatedInstruct files; [ChronoGPT/ChronoBERT](https://huggingface.co/manelalab) offers vintage decoder/encoder controls. They remain optional diagnostics, not replacements for the initial capable instruction candidate or evidence of trading edge. The [dated](../07_research/access_probes/dated_models_2026-12-06.json) and [chrono](../07_research/access_probes/chrono_models_2026-12-06.json) probes pin actual artifacts.

DatedGPT-2020-Instruct revision `407cf0c746be710a268e0ed54c012d43d0453b6c` claims a 2020 vintage, approximately 1.3B parameters and 2,048-token context; its card records an October 2026 SFT refresh. Resolve exact year-end boundary, current recipe/data lineage and absent explicit license declaration before acquisition. A historical-vintage checkpoint built later is a reconstructed control; it did not necessarily exist for a real trader in that historical year.

ChronoGPT-Instruct-19991231 revision `297f9ba7262dc86e71084ba214f4ee05a891c638` claims pre-cutoff training, approximately 1.55B parameters, 1,792-token context and MIT. ChronoBERT-20191231 revision `33a5fc6e87910b614cf4319eb995301195d9a99d` is an encoder, not an interchangeable chat backbone. Its card's example code names other vintages; override with the exact approved artifact rather than copying examples literally. Custom decoder loading also needs revision forwarding and matching tokenization; see the code review.

If used, compare one qualified vintage on an eligible subsequent period against the modern extraction arm under matched short-context evidence. Keep an encoder embedding control distinct from a generative extraction control. Smaller context/capacity and different architectures confound a naive ranking. Provider chronology claims, lexical filters and high-confidence date classifiers need independent auditing; they do not certify all hidden training sources or generated implications.

Selected primary ChronoInstruct sections now support the recorded strict filter, while the exact checkpoint training manifest remains unresolved. Its short completion probes are useful diagnostics, not exhaustive exposure evidence: require matched pre-cutoff ability controls and distinguish predictable cloze completions from otherwise unknowable facts. Missing recall alone cannot certify temporal purity. The paper's paid news/return study is not a released free market corpus or demonstrated transfer to our swing/options horizons. See chrono_paper_filter_review_2026-12-07.json for inspection depth.

## Public-artifact bound is different from an internal training cutoff

A further Qwen3 check now has stronger publication evidence: an April29,2025 archived official announcement names both4B and8B, with the replay payload matching CDX. Provider metadata at the selected revisions declares the same weight-shard SHA256 objects as the April28 upload revisions. Among the inspected configuration/tokenizer files, tokenizer_config.json has a different blob ID; the provider history records its May19 update. The selected current commits are dated July26,2025. Exact metadata hashes, shard identities, commits and archive evidence are in qwen_release_bound_2026-12-07.json. No weights were downloaded or independently hashed.

This does not reveal the internal pretraining/teacher cutoff. It supplies a candidate provenance chain for qualifying evaluation after a public artifact existed. A witnessed announcement is not a witnessed download of every weight/configuration byte; verify the actual files and all behavior-affecting artifacts before accepting a bound for a scored version. Do not substitute an April announcement date for a later tokenizer, adapter or runtime update.

An unknown internal cutoff does not make every future historical interval unknowable forever. Once the full artifact-existence bound and whole-system/data chronology are qualified, events after that bound can form a separately registered historical test, even if much earlier events remain retrospective diagnostics. Release-date evidence alone does not qualify the estimator, prompts, teacher, retrieval or labels. No post-release test window or clean backtest has been accepted here. A freeze now followed by prospective logging remains the strongest straightforward route; the eventual specialist can still learn all mature history in a separately versioned refit.
