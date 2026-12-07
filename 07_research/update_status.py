"""Generate current catalog/fixture counts and validate controlled source labels."""
import csv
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
            'model_run':False,'training_run':False,'market_backtest_run':False,
            'execution_status_scope':'Planning checkpoint: no execution registered here; this generator cannot detect outside runs. Update its execution source when run manifests are introduced.',
            'readiness':'Engineering checks exist; qualified pilot data, development-derived thresholds and accepted corrective training records remain pending',
            'counts_mean':'Indexed records and development designs, not qualified corpora or demonstrated skill'}
    return result


if __name__=='__main__':
    status=build()
    (ROOT/'07_research/PROJECT_STATUS.json').write_text(json.dumps(status,indent=2)+'\n')
    print(json.dumps(status['counts'],sort_keys=True))
