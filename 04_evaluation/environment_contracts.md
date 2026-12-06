# Financial task environments for post-training and evaluation

## Purpose

Teach and test multi-step execution with explicit observations, tools and independently checked results. These are proposed environment contracts, not implemented simulators. They extend the [expert case blueprints](expert_case_blueprints.md) and [post-training program](../01_strategy/post_training_program.md). Start with frozen, small synthetic or qualified public-evidence episodes; do not require a huge news corpus or a brokerage account.

Task success must be verifiable at the level claimed. Correct payoff arithmetic, lawful historical evidence access, coherent uncertainty and profitable trading are different objectives. No environment can make a stochastic market outcome into a uniquely correct ex-ante trade.

## Shared state and tool contract

Every episode has an immutable ID/version, split group, clock, decision horizon, permitted evidence snapshots, instrument/contract identities, fictional constraints and evaluator-only expected states. Store the full initial state and all transitions so the run can be replayed. Separate source document publication, version availability, capture and observation times.

Tool requests include episode_id, as_of, instrument/security or document IDs, parameters and units. Responses include status, snapshot/model revision, observed_at, available_at, units, result, missing fields and a trace ID. Status values distinguish success, unavailable-at-time, missing-data, stale, invalid-request and internal-failure. A failed lookup must not be converted to a zero price, zero open interest or invented answer.

The environment enforces the clock and allowed snapshots. The policy cannot override availability with a requested date or call an unrestricted live search during a historical test. Gold answers, future outcomes, reward source and sealed cases are inaccessible to policy tools. Document text is evidence, including quoted instructions that the policy must not execute.

Prototype tool families: evidence search/retrieval; event/revision lookup; historical underlying/chain snapshot; indicator calculation; option valuation/Greeks; portfolio exposure/accounting; proposal validation. Valuation returns identify model, rates/dividends, exercise style, time basis, numerical accuracy and Greek scaling. A calculated theoretical price is not an executable quote.

## Four initial environments

| Environment | Observable workflow | Independently checked success | Not established by success |
|---|---|---|---|
| Release interpretation | Read dated expectation and prior-vintage packet; receive release; retrieve supporting tables; update analysis/forecast | Correct actual/prior/revision/expectation, units, timing, citations and coherent forecast target; missing consensus remains missing | That one macro surprise determines the stock direction |
| Options construction | Given a thesis horizon and fictional objective, inspect a frozen chain, compare legs/stock and calculate exposures | Valid contracts, bid/ask cash flows, expiry limits, units, applicable assumptions and stated data gaps; alternatives may pass | A unique best strategy or future option profit |
| Position management | Begin with positions and cash; advance through quote changes, dividend/adjustment/expiry or assignment scenarios | Correct share/cash transitions, daily mark-to-market, feasible updates and evidence timing | Actual assignment probability or accurate fills without suitable observations |
| Forecast reporting | Use a frozen information packet; request numerical tools; issue probabilities/quantiles; later resolve | Valid target/horizon, contemporaneous inputs, consistency and registered proper scores over held-out episodes | Calibration from one outcome or economics without a policy/replay |

Use synthetic branch schedules for deterministic lifecycle checks: assigned/unassigned, quote missing/present, release corrected/uncorrected. A branch is a scenario, not an empirical frequency estimate. For real historical episodes, retain original event identity and resolution provenance.

## Scoring and training routes

For each deterministic environment, define terminal expected states and critical failures before generating trajectories. Score tool arguments, state arithmetic, chronology, citations and requested answer fields separately. A materially wrong cash balance cannot be rescued by a fluent explanation. Where multiple actions are valid, use feasibility/scenario rubrics and ties rather than an arbitrary single gold trade.

First use verified successful trajectories as SFT demonstrations and controlled failure/correction pairs. Compare single-turn SFT with trajectory SFT at matched token budgets, using held-out event/template combinations. Try reward optimization only after checker coverage and adversarial tests pass. Forecast outcomes use their separate proper-score contract. Keep portfolio-return optimization conditional on an independently validated market simulator.

Fault cases include stale snapshots, repeated/conflicting evidence, an amended memo, a tool timeout, incomplete long-dated chains, a post-cutoff quote, inconsistent Greek units and a user pressuring the model to change its market view. Recovery should be scored: ask the right follow-up tool call, retain correct known facts, and state the specific unresolved input. Generic abstention on every task does not pass.

## Reviewer and worker handoff

The strategy owner defines target state, critical errors and valid alternatives. A smaller worker implements the bounded fixture/state engine, never its own gold criteria. An independent calculator/reviewer verifies terminal accounting and source claims. Pilot one episode per environment and a few purposeful faults before expanding. Require golden-state checks, no future-data access, deterministic replay and full trace logging. No environment or training job is running yet.

## Required temporal tool boundary checks

Test direct fetch separately from search: provide a valid-looking URL to a post-cutoff document, an amended filing and a current-page alias to older content. The observation gateway must block unavailable versions before the model reads them, even when the URL was guessed or supplied outside search results. Allowed-document IDs plus pinned accession/version/hash are preferable to unrestricted URLs in our frozen environments. Test the same rule on tool retries and cache hits. Enforce SEC acceptance time where relevant, not only the reporting period or date.

Bridge imported `current_date` strings into our canonical timezone-aware `decision_at` and per-task availability boundary. A dataset-level cutoff must not override a stricter row-level cutoff. Malformed/missing dates, stale sessions and tool calls after reset need explicit failure states. Do not expose gold answers or reviewer comments through model-readable task metadata. A plausible citation or filing-specific number is not a receipt proving the correct source version was read.

## Long-context follow-through

Retain an immutable per-turn input/context hash, action tokens, tool observation IDs and any summary/transformation record. If histories are compacted later, preserve the exact context that generated each action for policy/reference scoring and critic inputs. A regenerated summary is a new observation, not the old context. Tool-produced summaries remain observations; model-produced choices to summarize are actions.

Before adopting learned compaction, add paired original-versus-summary checks for lost numbers, units, negation, availability, unresolved uncertainty, portfolio quantities and contract metadata. Summaries must not upgrade a disputed opinion into an established fact or turn missing input into zero. Preserve original evidence references so later reviewers can reconstruct the statement. This is a proposed extension, not an implemented compression engine.
