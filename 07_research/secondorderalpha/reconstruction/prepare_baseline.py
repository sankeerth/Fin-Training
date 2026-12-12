"""Prepare an offline supplied-evidence model job. Never calls/downloads a model."""
import hashlib
import json
import random
from pathlib import Path
from input_contract import project_elementary, project_episode, VERSION, strict_json

HERE=Path(__file__).resolve().parent
PROJECT=HERE.parents[2]
DEST=HERE.parent/'data'
SYSTEM=('Analyze only the supplied evidence. Follow the requested output contract. '
        'Separate facts, calculations, hypotheses and unknowns. Do not invent sources, '
        'indicator settings, forecast probabilities or fills. Provide a brief explanation '
        'referencing input fields where useful. No external tools or later information are available.')


def build():
    inputs=[strict_json(line) for line in (HERE/'diagnostic_inputs.jsonl').read_text().splitlines() if line.strip()]
    episodes=strict_json((HERE/'development_packets.json').read_text())
    jobs=[]
    for item in inputs+episodes:
        elementary='response_contract' in item
        visible=project_elementary(item) if elementary else project_episode(item)
        instruction=('Return one JSON object with answer and explanation. answer must contain the requested fields.'
                     if elementary else 'Return a concise analyst briefing addressing every supplied question. Keep observed state and conditional scenarios separate.')
        jobs.append(dict(case_id=item['case_id'],task_group='paired_fields' if elementary else 'episode_briefing',
                         max_new_tokens=512 if elementary else 2048,
                         messages=[dict(role='system',content=SYSTEM),
                                   dict(role='user',content=instruction+'\n\nEvidence packet:\n'+json.dumps(visible,sort_keys=True))]))
    random.Random(20261211).shuffle(jobs)
    for job in jobs:
        if any(identifier in json.dumps(job['messages']) for identifier in [r['case_id'] for r in inputs+episodes]):
            raise ValueError('Scoring identity leaked into model messages')
    identifiers=[j['case_id'] for j in jobs]
    if len(identifiers)!=len(set(identifiers)):
        raise ValueError('Duplicate model job IDs')
    payload=''.join(json.dumps(j,sort_keys=True)+'\n' for j in jobs)
    (DEST/'baseline_requests.jsonl').write_text(payload)
    candidates=json.loads((PROJECT/'07_research/access_probes/model_timelines_2026-12-06.json').read_text())['models']
    models=[dict(model_id=m['model_id'],revision=m['revision']) for m in candidates if m['model_id'] in ('Qwen/Qwen3-4B','Qwen/Qwen3-8B')]
    manifest=dict(status='Prepared only; no model execution, weights, outputs or scores',
                  purpose='Untouched supplied-evidence diagnosis before conditional analyst SFT; public development only',
                  candidate_conditions=models,requested_thinking_mode='nonthinking; executor must verify effective template support',
                  decoding=dict(do_sample=False,seed=0),tools=[],
                  execution_order_seed=20261211,identity_boundary='case_id/task_group are executor metadata, never model text; fresh independent context per request',
                  preparation_code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  requests='baseline_requests.jsonl',requests_sha256=hashlib.sha256(payload.encode()).hexdigest(),
                  request_count=len(jobs),task_groups={'paired_fields':len(inputs),'episode_briefing':len(episodes)},
                  input_schema_version=VERSION,
                  source_hashes={name:hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in ('diagnostic_inputs.jsonl','development_packets.json','input_contract.py','market_contract.py')},
                  attempt_policy='Exactly one attempt per request; failures retained; no answer-aware retry',
                  executor_must_record=['runner/library versions','weight file identities','effective template and thinking flag','precision/quantization','generation settings and output limits','raw output hash and parse status','tool/network boundary'],
                  submission='Executor attaches immutable case_id to model answer/explanation externally; split elementary response JSONL from separately reviewed briefings',
                  scoring='reconstruction/score_diagnostic.py for14 field questions; unfilled briefing_review.template.json for3 episodes',
                  forbidden_model_inputs=['answer keys','development outcomes','replay results','full future price samples','current web access'],
                  limits=['No independent custody or sealed generalization claim','Numeric fields do not score explanation truth','Already-public cases cannot become protected tests','No additional downloads/installations authorized by this preparation script'])
    (DEST/'baseline_job.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print(json.dumps({'prepared_requests':len(jobs),'models':models,'model_calls':0,'requests_sha256':manifest['requests_sha256']}))


if __name__=='__main__':build()
