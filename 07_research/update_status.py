"""Generate current catalog/fixture counts and validate controlled source labels."""
import ast
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
from datetime import datetime, timezone

ROOT=Path(__file__).resolve().parent.parent


def rows(path):
    with (ROOT/path).open(newline='') as f:
        reader=csv.DictReader(f)
        result=list(reader)
    if any(None in row or any(v is None for v in row.values()) for row in result):
        raise ValueError(f'Malformed CSV: {path}')
    first=next(iter(result[0])) if result else None
    if first and len({r[first] for r in result})!=len(result):
        raise ValueError(f'Duplicate primary key: {path}')
    return result


def build():
    sources=rows('03_data/source_index.csv')
    if any(r['verification_status'] not in {'lead','evidence_recorded'} for r in sources):
        raise ValueError('Noncanonical verification_status')
    dispositions={'prioritize_qualification','optional','redundant','unsuitable','unresolved','paid_gap_candidate'}
    if any(r['disposition'] not in dispositions for r in sources):
        raise ValueError('Noncanonical disposition')
    prompts=[json.loads(l) for l in (ROOT/'04_evaluation/starter/fixtures/prompts.jsonl').read_text().splitlines() if l.strip()]
    keys=[json.loads(l) for l in (ROOT/'04_evaluation/starter/fixtures/answer_keys.jsonl').read_text().splitlines() if l.strip()]
    families=rows('04_evaluation/evaluation_case_index.csv')
    if {r['case_id'] for r in prompts}!={r['case_id'] for r in keys} or len(prompts)!=len(keys):
        raise ValueError('Prompt/key mismatch')
    if any(p['case_family'] not in {r['case_id'] for r in families} for p in prompts):
        raise ValueError('Invalid evaluation family')
    booleans=[r['expected'] for k in keys for r in k['checks'].values() if type(r['expected']) is bool]
    module=ROOT/'07_research/secondorderalpha/reconstruction'
    module_inputs=[json.loads(line) for line in (module/'diagnostic_inputs.jsonl').read_text().splitlines() if line.strip()]
    module_keys=[json.loads(line) for line in (module/'diagnostic_keys.jsonl').read_text().splitlines() if line.strip()]
    input_ids=[r['case_id'] for r in module_inputs]
    key_ids=[r['case_id'] for r in module_keys]
    if len(set(input_ids))!=len(input_ids) or len(set(key_ids))!=len(key_ids) or set(input_ids)!=set(key_ids):
        raise ValueError('Module diagnostic IDs duplicated or mismatched')
    pairs=Counter(r['family'] for r in module_keys)
    if any(n!=2 for n in pairs.values()):
        raise ValueError('Module diagnostic pairs must have two members')
    reports=[json.loads((module/name).read_text()) for name in ('replay_results.json','spy_transfer_results.json')]
    for report in reports:
        required={'causal_replay.py','reconstruct.py','market_contract.py','calendar_check.json','replay_spec.json', 'smh_price_sample.json' if report['instrument']=='SMH' else 'spy_transfer_sample.json'}
        if set(report['hashes']) != required:
            raise ValueError('Incomplete replay dependency set')
        for filename,expected in report['hashes'].items():
            if hashlib.sha256((module/filename).read_bytes()).hexdigest()!=expected:
                raise ValueError('Stale replay report hash: '+filename)
    baseline_job=json.loads((module.parent/'data/baseline_job.json').read_text())
    if hashlib.sha256((module.parent/'data/baseline_requests.jsonl').read_bytes()).hexdigest()!=baseline_job['requests_sha256']:
        raise ValueError('Baseline request payload hash mismatch')
    for filename,expected in baseline_job['source_hashes'].items():
        if hashlib.sha256((module/filename).read_bytes()).hexdigest()!=expected:
            raise ValueError('Stale baseline source: '+filename)
    if hashlib.sha256((module/'prepare_baseline.py').read_bytes()).hexdigest()!=baseline_job['preparation_code_sha256']:
        raise ValueError('Stale baseline preparation code')
    derivation=json.loads((module/'episode_derivation_manifest.json').read_text())
    for filename,expected in dict(derivation['hashes'],**derivation['outputs']).items():
        if hashlib.sha256((module/filename).read_bytes()).hexdigest()!=expected:
            raise ValueError('Stale episode derivation: '+filename)
    engineering=json.loads((module/'diagnostic_engineering.json').read_text())
    for report in engineering['reports'].values():
        for filename,expected in report['scoring_hashes'].items():
            if hashlib.sha256((ROOT/filename).read_bytes()).hexdigest()!=expected:
                raise ValueError('Stale diagnostic scoring dependency: '+filename)
    module_status=dict(prepared_baseline_requests=baseline_job['request_count'],status='Public retrospective development only; not included in canonical starter counts',
                       integration_prototype_cases=len(json.loads((module.parent/'data/integration_diagnostic.json').read_text())['cases']),
                       protected_cases=sum(x['partition']=='protected_test' for x in json.loads((module.parent/'data/split_registry.json').read_text())['records']),
                       reconstructed_episode_packets=len(json.loads((module/'development_packets.json').read_text())),
                       paired_question_cases=len(module_inputs),paired_families=len(pairs),
                       replay_input_price_rows=sum(len(json.loads((module/name).read_text())['rows']) for name in ('smh_price_sample.json','spy_transfer_sample.json')),
                       local_test_methods_defined=sum(isinstance(node,ast.FunctionDef) and node.name.startswith('test_')
                           for path in module.glob('test_*.py') for node in ast.walk(ast.parse(path.read_text()))),
                       replay_instruments=[r['instrument'] for r in reports],
                       completed_trades_zero_cost=sum(len(r['scenarios'][0]['closed_trades']) for r in reports),
                       model_responses_scored=False,independent_expert_review_run=False,
                       report='07_research/secondorderalpha/reconstruction/README.md')
    starter_root=ROOT/'09_untuned_analyst_benchmark'
    starter_manifest=json.loads((starter_root/'manifest.json').read_text())
    for filename,expected in starter_manifest['model_input_hashes'].items():
        if hashlib.sha256((starter_root/filename).read_bytes()).hexdigest()!=expected:
            raise ValueError('Stale standalone starter prompt hash: '+filename)
    starter_cases=json.loads((starter_root/'evaluator_only/case_registry.json').read_text())['cases']
    starter_status=dict(prepared_prompts=len(starter_cases),instruments=len({c['instrument'] for c in starter_cases}),
                        publication_groups=len({c['publication_group'] for c in starter_cases}),
                        report='09_untuned_analyst_benchmark/README.md',
                        scope='Separate public retrospective convenience starter; not canonical/protected cases; no model outputs or accepted labels registered')
    harness_path=starter_root/'evaluation/harness_development_summary.json'
    harness_status={'registered_provider_calls':0,'scope':'No external harness development summary registered'}
    retired_prior_inference=False
    if harness_path.exists() and json.loads(harness_path.read_text()).get('retired'):
        retired_prior_inference=True
        harness_status={'registered_provider_calls':0,'scope':'Prior harness-development result artifacts retired at explicit user request'}
    elif harness_path.exists():
        harness=json.loads(harness_path.read_text())
        calls=sum(r['model_calls'] or 0 for r in harness['records'])
        if calls!=harness['actual_provider_calls'] or calls!=harness['provider_receipt_files_count']:
            raise ValueError('Harness provider-call summary mismatch')
        checked=0
        for record in harness['records']:
            path=Path(record['result_path'])
            if path.exists():
                if hashlib.sha256(path.read_bytes()).hexdigest()!=record['result_sha256']:
                    raise ValueError('Stale external harness result fingerprint')
                checked+=1
        harness_status=dict(registered_provider_calls=calls,registered_attempts=len(harness['records']),
                            locally_verified_result_files=checked,comparison=harness['comparison'],
                            report=str(harness_path.relative_to(ROOT)),scope=harness['scope'])
    final_path=starter_root/'evaluation/inkling_results_summary.json'
    final_status=None
    if final_path.exists() and json.loads(final_path.read_text()).get('retired'):
        retired_prior_inference=True
        starter_status['scope']='Earlier budget-limited runs retired; corrected OpenCode-only development rerun authorized, not yet registered as completed'
    elif final_path.exists():
        final=json.loads(final_path.read_text())
        for filename,want in final.get('artifacts',{}).items():
            path=Path(filename)
            if path.exists() and hashlib.sha256(path.read_bytes()).hexdigest()!=want:
                raise ValueError('Stale registered Inkling evaluation artifact: '+filename)
        final_status=dict(attempts=sum(h['attempts'] for h in final['harnesses'].values()),
                          registered_provider_calls=sum(h['usage']['forwarded_model_calls'] for h in final['harnesses'].values()),
                          context_tokens=final['context_tokens'],harnesses={k:v['status_counts'] for k,v in final['harnesses'].items()},
                          diagnostic_labels=final['qualified_labels'],pending_labels=final['pending_labels'],
                          clean_input_audited_forecasts=final['clean_input_audited_forecasts'],
                          report=final['report_path'],scope=final['scope'])
        starter_status['scope']='Two completed15-case Inkling price-only retrospective runs registered; no protected generalization or trading-edge claim'
        starter_status['executed_evaluation']=final_status
    result={'generated_at':datetime.now(timezone.utc).isoformat(),
            'counts':dict(sources=len(sources),books=len(rows('03_data/book_index.csv')),
                          repositories=len(rows('07_research/repository_inventory.csv')),
                          methods=len(rows('07_research/post_training_evidence.csv')),
                          authors=len(rows('03_data/individual_sources.csv')),
                          evaluation_families=len(families),development_cases=len(prompts),
                          synthetic_cases=sum(p['case_id'].startswith('D') for p in prompts),
                          source_cases=sum(p['case_id'].startswith('R') for p in prompts),
                          worker_specs=len(list((ROOT/'03_data/worker_specs').glob('*.md'))),
                          experiment_hypotheses=len(rows('05_experiments/experiment_register.csv'))),
            'development_boolean_checks':{'expected_true':booleans.count(True),'expected_false':booleans.count(False)},
            'active_order':'01_strategy/roadmap.md',
            'model_run':retired_prior_inference or harness_status['registered_provider_calls']>0 or final_status is not None,
            'model_run_scope':'Prior budget-limited inference occurred; its results retired at user request. Corrected OpenCode-only rerun authorized' if retired_prior_inference else ('Registered completed analyst diagnostic; see separate starter status' if final_status else 'Registered harness-development inference; no final15 analyst forecast scores yet'),
            'training_run':False,'market_backtest_run':True,
            'market_backtest_scope':'Bounded current-version price-only causal development policy replay; not model forecasts or a qualified edge test',
            'qualified_predictive_edge_established':False,
            'analyst_module_development':module_status,
            'separate_untuned_analyst_starter':starter_status,
            'harness_development':harness_status,
            'execution_status_scope':'Local replay manifests and code/spec/input hashes are checked; model/training status reflects registered project work only. This generator cannot detect outside runs or certify data provenance, independent custody or economic validity.',
            'readiness':'Engineering checks exist; qualified pilot data, development-derived thresholds and accepted corrective training records remain pending',
            'counts_mean':'Indexed records and development designs, not qualified corpora or demonstrated skill'}
    return result


if __name__=='__main__':
    status=build()
    (ROOT/'07_research/PROJECT_STATUS.json').write_text(json.dumps(status,indent=2)+'\n')
    print(json.dumps(status['counts'],sort_keys=True))
