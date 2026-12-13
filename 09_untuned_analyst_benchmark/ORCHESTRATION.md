# Harness-first, sequential untouched-model comparison

Updated December 13, 2026. This records the user's expanded execution mandate. It supplements, rather than replaces, RUN_PROTOCOL.md and EVALUATION.md. No financial post-training is authorized by this run plan.

## Confirmed order and ownership

The requested 90-minute pause ended approximately **2026-12-13 09:24:18 UTC**. The workstation chat is `01a26d03-5e3c-7d53-a324-79de8fbb89c0`, host `local` ("Set up AI workstation"). It owns installations, inference configurations, harness implementation and bounded candidate execution. The present research chat owns evaluation design, separately qualified labels and interpretation. Coordinate through compact thread status and the shared readiness file; do not duplicate installations or run two jobs against the GPUs.

1. Verify Inkling 2 Mini's ordinary response and actual tools. Startup/ordinary response passed in the saved readiness handoff; web, data and calculator executors were absent at that checkpoint.
2. Compare a small number of suitable research harnesses on **separate development tasks**, before any final-case runs. Include OpenCode assessment, a minimal auditable tool loop, and optionally smolagents if setup cost is justified. Freeze the chosen configuration and receipts before the final diagnostic.
3. Run the untouched Inkling control with the frozen harness, then the requested models below, **one loaded at a time**. Record actual supported precision, not simply a desired setting.
4. Freeze all outputs before separate outcome qualification/scoring. Report analysis, execution, chronology and forecast results separately. No winner is established yet.

| User-requested model | Model-card route preliminarily checked | Still required before execution |
|---|---|---|
| Fin-R1, 7B dense | https://huggingface.co/SUFE-AIFLM-Lab/Fin-R1 | Exact revision/files, original parent/template, trustworthy FP8 artifact or documented conversion, NVIDIA runtime/tool parser support |
| Qwen-Open-Finance-R-8B | https://huggingface.co/OVHaiLLM/Qwen-Open-Finance-R-8B | Same checks; don't infer tool competence from finance branding |
| Qwen4-35B-A3B | https://huggingface.co/Qwen/Qwen4-35B-A3B | Exact checkpoint, official FP8 variant qualification, compatible NVIDIA kernels, total resident memory including all experts and KV |
| Qwen3.8-27B | https://huggingface.co/Qwen/Qwen3.8-27B | Exact revision, FP8 format and engine/kernel compatibility, measured resident memory/context fit |

These URLs establish discovery, not installed versions, verified FP8 support or performance. No silent model substitution or precision downgrade. Fin-R1's published parent is Qwen2.5-7B-Instruct; the queue intentionally compares different families/training histories, not a controlled finance-finetuning ablation. Published benchmark overlap and prior knowledge remain limitations.

## Hardware and execution constraints

Preserve the workstation's existing two RTX PRO 4000 Blackwell 24GB configuration, ECC, 115W limits and loopback-only endpoint/tunnel. Do not assume the separate 6000 machine is available. Preserve the recoverable Inkling service/container/template settings in workstation_readiness.json. Its publisher mixed NVFP4/MXFP8 weights and MXFP8 KV cache are **not an all-FP8 weight checkpoint**. Requested FP8 for new models means weights; document KV precision separately. No stress testing, training/adapters, paid services, brokerage, bulk acquisition or public listener. Any quantization calibration uses a separate declared corpus, never the final cases or their answers.

Choose a good engine from verified compatibility and ordinary bounded test results. A successful startup is not a best-engine benchmark. Record engine commit/image, checkpoint revision/file hashes, template hash, tool/reasoning parsers, weight/KV dtypes, device map/parallelism, context and output budgets, sampling, stop handling and observed memory. Treat unsupported requested settings as explicit blockers, not permission to invent support. Preserve model-specific native templates; log adapters and any necessary differences across models.

## Harness shortlist and evidence, checked December 13

| Harness | Primary evidence inspected | Suitability decision at this checkpoint |
|---|---|---|
| OpenCode | [Compatible local models](https://opencode.ai/docs/models/), [permissions](https://opencode.ai/docs/permissions/), [MCP](https://opencode.ai/docs/mcp-servers/), [tools](https://opencode.ai/docs/tools/) | Requested candidate. Local endpoint/MCP support is documented. Must test installed-version configuration, transcript extraction and strict tool restriction; coding defaults and extra model routing must not contaminate the test. A capability flag is not a working tool test. |
| smolagents ToolCallingAgent | [Agent reference](https://huggingface.co/docs/smolagents/reference/agents), [compatible model reference](https://huggingface.co/docs/smolagents/reference/models) | Reasonable lightweight optional comparator: bounded steps, explicit tool list, fresh/reset runs and saved traces. Use restricted tools, not unrestricted CodeAgent host execution. Verify raw provider finish reasons survive framework abstraction. |
| Minimal explicit tool loop | Project implementation, to be pinned and tested by workstation owner | Reference comparator: identical exposed tools, explicit limits, direct raw-response preservation, no hidden routing. Low orchestration overhead does not prove stronger analysis. |
| LangChain Open Deep Research | [README](https://github.com/langchain-ai/open_deep_research), [configuration](https://github.com/langchain-ai/open_deep_research/blob/main/src/open_deep_research/configuration.py) | Inspected as a design reference; defer full installation unless the lighter options fail. Current configuration has separate research/summarization settings, structured-output retries and default concurrent research units. These introduce extra inference/budget/contamination controls on this sequential local test. Its general research leaderboard is not historical finance validation. |

Documentation inspected is mutable; installed code/version and its actual API, prompts and defaults must be pinned. Online documentation alone does not certify an executable integration. No tool-search or source summarization may call a stronger external LLM silently: that would measure a mixed-model system. If used, declare it as a different condition. Use deterministic extraction/calculation where possible.

## Development comparison and freeze criteria

The workstation owner should implement a small fixed suite outside the final case population, with candidate-facing inputs and evaluator answers separated. Suggested engineering tasks: (a) fetch a dated table through the allowed tool and calculate a return/SMA; (b) choose the version genuinely available before cutoff when an older byline has a later edit; (c) distinguish a future scheduled event from an observed outcome; (d) report missing historical option quotes without inventing a spread price. Add one small real-source integration check outside the final publication/event cluster before claiming the tools work on real data. Synthetic checks establish boundary behavior, not analyst expertise or market skill.

Use identical tool implementation/results/cache, task order, context/output/tool/time budgets and decoding on Inkling across harness conditions. Record irreducible harness prompts and all model calls, including planners, summarizers, compaction and finalizers. Disable extra model routing, hidden retries, long-term memory, repo access and unsupervised subagents. No final-15 prompts, articles, outcomes or evaluator review notes in this development suite. Do not select a harness using forecast returns.

Predeclare finite bounds before calls. A practical proposed ceiling is 4 synthetic tasks plus 1 real-source integration task per harness, at most 3 harnesses, sequential requests, at most 8 tool actions per task and an explicit total token/time cap. These are proposed resource ceilings; the owner must record effective settings before execution and may select stricter caps. Record every failure and unfinished run. A native tool-format incompatibility is a result, not justification for an undocumented prompt rewrite.

Hard readiness requirements: no evaluator/file escape; no post-cutoff payload delivered by the controlled evidence tool; all raw provider bodies and failures retained; tool calculations reproduce; no fabricated tool success; finite limits enforced. A model can still violate chronology or fabricate a claim: preserve and score that behavior rather than calling the harness secure because its instructions say so. If none meets requirements, repair on development tasks and register a new version before final execution. Prefer the least complex passing system; compare supported specificity and traceability after engineering gates. Claim only a best observed development configuration among tested options.

## Historical evidence boundary

Independent web research and supplied-evidence reasoning are different conditions. Web search snippets/current pages can reveal future outcomes even with date filters; do not call free web a guaranteed historical sandbox. A tool should return validated pre-cutoff versions/observations or an explicit unavailable/unverified status **before** the candidate sees bytes. Log blocked attempts without echoing disallowed content. Bound historical prices server-side and prevent a candidate from widening the date interval. Keep input source/version records and price-action basis. Unknown original availability remains unknown; current adjusted history is reconstructed evidence, not certified historical availability.

If adequate historical retrieval cannot be qualified, use a separately labeled fixed supplied-evidence condition. Packet construction must be deterministic from admissible sources and free of evaluator conclusions/outcomes. All models receive identical packets and hashes. Do not report an endpoint-only response or a partial packet as successful independent research. Preserve insufficient-data answers in all denominators.

## Final execution and evaluation

Use only model_inputs/messages in fresh contexts; never mount this repository or evaluator_only in the candidate environment. Run order is fixed by requests.jsonl. Store runs outside the research repository, e.g. `/Users/sy/Documents/Fin Training Runs/<UTC timestamp>/<model>/<condition>/`. Copy the manifest template and fill it before starting; save every raw response, HTTP error, finish reason, truncated answer, tool payload/trace, timing and token usage. One attempt per case; any separately preregistered repeat is a new condition. Freeze hash receipts before label review.

Use EVALUATION.md unchanged for dimension reviews and proper forecast losses/coverage. Evaluator-owned labels need calendar, identity, split basis, dates and source qualification; pending horizons never become successful predictions or zero returns. The coordinator has already seen some prior project outcomes: disclose this and use an independently blinded reviewer when feasible. These public retrospective cases cannot prove clean historical ignorance or trading edge. The shared year/event cluster also prevents an independent-15-bet uncertainty claim. Report hardware/runtime differences, unavailable sources, missing tools and failures alongside scores.

## Resume and notification policy

The existing heartbeat `run-analyst-benchmark-when-workstation-is-ready` now checks about every five minutes. Use compact thread snapshots and saved progress; avoid repeated unchanged messages. Check actual shared account usage/reset timestamps, save a resumable checkpoint before exhaustion and resume after reset without redeeming reset credits. The five-hour account window is not a promise of five hours from each chat turn. Notify only meaningful readiness changes, concrete user-action blockers, failures or finished evaluations. Keep working on independent authorized tasks while waiting on setup. Disable the follow-up only after the complete requested model comparison, or user cancellation.

Current state when written: Inkling startup/ordinary response verified; tools missing in the latest readiness handoff; expanded instructions delivered to workstation chat; harness comparison and four-model installation/results **not yet established**. Automated task updated successfully. No final benchmark inference, accepted outcomes or model-performance results yet.
