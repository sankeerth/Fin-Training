# Prospective paper trading plan

Paper trading is a later validation stage. No account creation, credentials, orders or broker integration is authorized by this document alone.

Freeze checkpoint, adapter, prompts, tools and strategy version before the evaluation interval. Archive inputs and proposed actions before outcomes occur, including abstentions. Log order intentions, validation decisions, broker acknowledgments, simulated fills, position changes and attribution. Keep training changes out of the active evaluation window; start a new version when changes are necessary.

Evaluate both whether the model adds decision value and whether the full system functions reliably. A simulator's fill policy is not evidence of real execution quality. Evaluation length should depend on independent decisions, horizons and regimes rather than a fixed short calendar period.

Candidate: [Alpaca paper trading](https://docs.alpaca.markets/us/docs/paper-trading), reviewed 2026-12-04. Its documentation identifies simulated fills and differences from live trading. Broker, data entitlements, options support, account balance and risk limits are deferred. Robinhood is currently a reference for desired options coverage, not a selected integration.

## Forecast logging can precede brokerage integration

A frozen prospective forecasting comparison does not require a trading account. Once its source/target/model gates pass, log the registered A/B/C forecasts and an untouched reference under the same opportunities, evidence cutoff and deadline. Evaluate proper scores as labels mature. An order/fill experiment is a later, separately qualified layer; forecast logs do not establish executable returns. No logging service, broker connection or ongoing collector has been started.

The runner, not the candidate, owns the schedule, IDs and deadlines. Before each decision it records the eligible opportunity and available evidence versions; afterward it records submission receipt, raw output hash, parse/validation result and final accepted forecast. Late or failed submissions remain late/missing under the fixed policy. Never regenerate a missed historical forecast and present it as timely. Keep runner receipt metadata outside the candidate prediction JSONL, whose allowed fields remain only ID and probability/quantiles.

| Record | Required evidence | Failure treatment |
|---|---|---|
| System freeze | Exact weights/adapter/tokenizer/template, estimator/calibrator, code, feature schema and source snapshot policy | Any material change creates a new system version |
| Opportunity | Registered source/calendar/eligibility rule, target and deadline; changes logged before outcome inspection | Missing release or evidence remains visible; no favorable-case deletion |
| Input version | Original URL/source ID, content hash, claimed publication/modification, collector receipt, availability bound and ingestion assumption | Unknown first-public time stays null; absent or late evidence cannot be backdated |
| Submission | Runner start/receipt clocks, forecast ID, system ID, raw/final hashes, validation and latency | Deadline failure cannot become an on-time success through later reformatting |
| Outcome snapshot | Independently owned target data, resolution/maturity clocks, accounting version and corrections | Preserve all pending/unresolved/censored states; corrections create a new snapshot |

A local timestamp or hash chain alone does not prove when a forecast existed: both can be rewritten by their owner. Preserve a runner log with controlled access and an independently witnessed receipt/time anchor appropriate to the research setting before making strong prospective claims. A Git author date is not a trusted time receipt. Do not publish predictions, evidence bodies or credentials as a side effect of creating an anchor. Select the retention/receipt mechanism before execution; this document does not authorize an external service.

For future news/release capture, distinguish the provider's publication claim from our first observed bytes. A collector receipt can establish a conservative availability bound for that exact version; add measured or explicitly assumed ingestion latency. Store new content hashes as new versions, including corrections. A later changed page never overwrites the earlier decision packet. Syndicated copies retain separate source/version identities. Metadata-only feed access does not establish full article access.

Freeze the analysis dates and stopping rule. Exploratory running dashboards may debug operations but must not become repeated unregistered significance tests. A favorable early resolved subset remains provisional while registered outcomes are immature. When a new model learns from matured results, preserve the old frozen control, give the new model a new version and collect fresh evidence; its score does not inherit the old model's prospective record. Longer horizons need their own maturity and effective-sample accounting.
