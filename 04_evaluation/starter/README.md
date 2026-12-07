# Evaluation starter, version 0.3

Twenty-eight development cases run without downloading a corpus: twenty-two original hypothetical fixtures and six original questions over seven small manually checked source fact extracts. They cover arithmetic, options payoffs and units, macro expectations, historical availability and missing contracts. They are a scorer/calibration starter, not a complete benchmark or proof of forecasting ability. No model has been evaluated yet.

Use [prompts.jsonl](fixtures/prompts.jsonl) as model inputs. Each response must be one JSONL record with case_id, answer (an object of requested fields), and optionally explanation. The prompt asks for the answer object; the runner or operator attaches the case_id. Never send [answer_keys.jsonl](fixtures/answer_keys.jsonl) to a candidate model. Preserve raw output separately; record parse failures rather than silently repairing a wrong answer with a stronger model.

Run from this folder:

```sh
python3 score.py --responses results/model_responses.jsonl --output results/score.json
```

Example record shape (illustrative invented ID, not a valid suite answer):

```json
{"case_id":"CASE_ID","answer":{"requested_field":123},"explanation":"Short supporting calculation or evidence."}
```

All required fields in a case must pass for a case pass. Missing responses count as failures; duplicate/unknown IDs stop scoring. Booleans are not accepted as numeric answers; nonfinite numeric answers fail. String fields require the explicitly requested format, except timestamp rules compare timezone-aware instants rather than spelling. Numerical tolerance is for representation noise, not economic approximation. Extra explanation is not automatically judged: a correct numeric JSON object can coexist with a dangerous explanation, so human review remains required.

For each run save checkpoint revision, adapter hash if applicable, prompt/case version, tool mode, tokenizer/chat template, generation settings, raw responses, parsing failures and tool traces. Compare models with identical evidence and tool access; separately label experiments with different tools. Report every case and failure category, not only one average.

These visible development fixtures and their variants must be excluded from training. They are not a sealed final test. Create independently authored, held-back documents/events and numerical variants for model promotion, with reviewer ownership separate from training-example generation. The source facts and limitations are in [evidence_packets.jsonl](fixtures/evidence_packets.jsonl). These are curated extracts, not original archived-page captures. The full [evaluation implementation plan](../evaluation_implementation_plan.md) covers the additional stages.

Extract hashing convention: remove `extracted_record_sha256`, serialize the remaining object as UTF-8 JSON with sorted keys, separators `(',', ':')`, and `ensure_ascii=False`, then SHA-256 those bytes. This standardizes two earlier JSON-spacing conventions without changing the selected facts. Hashes identify our extracted records; they do not prove original publication time or original webpage bytes. Embedded model packets are reduced views: curator limitation/verdict fields and full-extract hashes are excluded. Audit their retained facts against the full stored extracts; do not claim the reduced view has the full-extract hash.

Version 0.2 adds D018/V34 chart-time alignment to the earlier development collection. Existing case versions and source extracts are unchanged. Record both suite version and exact prompt/key manifest hashes when running a comparison; never merge scores from different case collections as though they were identical.


Version 0.3 removes curator answer cues, corrects family identifiers, accepts equivalent D011 timestamps, reports Boolean performance by expected polarity and adds four original source-sufficient counterexamples (D019–D022). Numerical known-answer controls can still pass with a bad explanation: reasoning_score is explicitly null and explanation_review remains not_scored. That is a hard boundary on interpretation, not a claim to have solved explanation evaluation. Do not rebalance a real forecast test to match this artificial development collection.
