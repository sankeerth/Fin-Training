"""One-attempt, denominator-preserving runner/normalizer. No built-in model backend.

Offline: --attempts adapter_records.jsonl. Optional --command accepts a JSON argv
array for a user-supplied local adapter; each request JSON arrives on stdin.
Adapter stdout: {raw_output: string, finish_reason: stop|length, ...metadata}.
No shell, network, key loading or answer-key access in this module.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
from datetime import datetime, timezone

ROOT=Path(__file__).resolve().parent

def unique(pairs):
    out={}
    for k,v in pairs:
        if k in out:raise ValueError('Duplicate JSON key: '+k)
        out[k]=v
    return out

def strict(text):
    return json.loads(text,object_pairs_hook=unique,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('Nonfinite JSON')))

def digest(data):return hashlib.sha256(data).hexdigest()

def normalize(jobs,attempts):
    ids=[j['case_id'] for j in jobs]
    if len(ids)!=len(set(ids)):raise ValueError('Duplicate request ID')
    indexed={}
    for a in attempts:
        if type(a) is not dict or a.get('case_id') not in ids:raise ValueError('Unknown/missing adapter case ID')
        if a['case_id'] in indexed:raise ValueError('Duplicate adapter case ID; retries not permitted')
        indexed[a['case_id']]=a
    audit=[];fields=[];briefings=[]
    for j in jobs:
        a=indexed.get(j['case_id']);raw=a.get('raw_output') if a else None
        status='missing_attempt' if a is None else a.get('execution_status','completed')
        parsed=None
        if status=='completed':
            if type(raw) is not str:status='invalid_adapter_output'
            elif a.get('finish_reason')!='stop':status='truncated_or_unknown_finish'
            elif j['task_group']=='paired_fields':
                try:
                    parsed=strict(raw)
                    if type(parsed) is not dict or set(parsed)!={'answer','explanation'} or type(parsed['answer']) is not dict or type(parsed['explanation']) is not str:
                        raise ValueError('Invalid structured response schema')
                    # Requested fields come from model-visible contract, never keys.
                    evidence=strict(j['messages'][1]['content'].split('Evidence packet:\n',1)[1])
                    if set(parsed['answer'])!=set(evidence['answer_fields']):raise ValueError('Missing or extra answer fields')
                except (ValueError,TypeError,KeyError,json.JSONDecodeError):status='parse_or_schema_failure';parsed=None
            elif not raw.strip():status='empty_briefing'
        record=dict(case_id=j['case_id'],task_group=j['task_group'],status=status,
                    raw_output=raw,raw_output_sha256=digest(raw.encode()) if type(raw) is str else None,
                    finish_reason=a.get('finish_reason') if a else None,attempt=a,
                    parsed_response=parsed if status=='completed' else None)
        audit.append(record)
        if j['task_group']=='paired_fields':fields.append(dict(case_id=j['case_id'],answer=parsed['answer'] if status=='completed' else None,explanation=parsed['explanation'] if status=='completed' else '',execution_status=status))
        else:briefings.append(record)
    return audit,fields,briefings


def run(jobs,command,timeout):
    if type(command) is not list or not command or any(type(x) is not str for x in command):raise ValueError('Command must be JSON argv array')
    attempts=[]
    for job in jobs:
        record=dict(case_id=job['case_id'],started_at_utc=datetime.now(timezone.utc).isoformat())
        try:
            p=subprocess.run(command,input=json.dumps(job),text=True,capture_output=True,timeout=timeout,check=False)
            record.update(adapter_stdout=p.stdout,adapter_stderr=p.stderr,returncode=p.returncode)
            if p.returncode:record['execution_status']='adapter_error'
            else:
                try:
                    envelope=strict(p.stdout)
                    if type(envelope) is not dict or type(envelope.get('raw_output')) is not str:raise ValueError('Invalid adapter envelope')
                    record.update(raw_output=envelope['raw_output'],finish_reason=envelope.get('finish_reason'),runner_metadata=envelope.get('runner_metadata'),execution_status='completed')
                except (ValueError,TypeError):record['execution_status']='invalid_adapter_output'
        except subprocess.TimeoutExpired as exc:
            record.update(execution_status='timeout',adapter_stdout=exc.stdout.decode(errors='replace') if isinstance(exc.stdout,bytes) else exc.stdout,adapter_stderr=exc.stderr.decode(errors='replace') if isinstance(exc.stderr,bytes) else exc.stderr)
        except OSError as exc:record.update(execution_status='adapter_unavailable',error=str(exc))
        attempts.append(record)
    return attempts


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--job',type=Path,default=ROOT.parent/'data/baseline_job.json')
    mode=p.add_mutually_exclusive_group(required=True);mode.add_argument('--attempts',type=Path);mode.add_argument('--command')
    p.add_argument('--timeout',type=float,default=180);p.add_argument('--output',type=Path,required=True)
    a=p.parse_args()
    if not 0<a.timeout<float('inf'):raise ValueError('Positive timeout required')
    if a.output.exists():raise ValueError('Use a new output directory; do not overwrite a run')
    manifest=strict(a.job.read_text());request_path=a.job.parent/manifest['requests'];payload=request_path.read_bytes()
    if digest(payload)!=manifest['requests_sha256']:raise ValueError('Stale baseline payload')
    jobs=[strict(x) for x in payload.decode().splitlines() if x.strip()]
    if len(jobs)!=manifest['request_count']:raise ValueError('Request count mismatch')
    # Source files may be needed for freshness, never answer/outcome artifacts.
    if digest((ROOT/'prepare_baseline.py').read_bytes())!=manifest['preparation_code_sha256']:raise ValueError('Stale preparation code')
    for name,h in manifest['source_hashes'].items():
        if digest((ROOT/name).read_bytes())!=h:raise ValueError('Stale source/schema: '+name)
    attempts=[strict(x) for x in a.attempts.read_text().splitlines() if x.strip()] if a.attempts else run(jobs,strict(a.command),a.timeout)
    if a.command:
        required={'model_id','revision','weight_identities','effective_template_sha256','thinking_mode','precision','library_versions','decoding'}
        candidates={(x['model_id'],x['revision']) for x in manifest['candidate_conditions']}
        for attempt in attempts:
            if attempt.get('execution_status')!='completed':continue
            metadata=attempt.get('runner_metadata')
            if type(metadata) is not dict or not required<=set(metadata) or any(metadata.get(k) is None for k in required) or (metadata.get('model_id'),metadata.get('revision')) not in candidates:
                attempt['execution_status']='invalid_runner_metadata'
    audit,fields,briefings=normalize(jobs,attempts)
    a.output.mkdir(parents=True)
    for name,rows in [('attempts.jsonl',attempts),('audit.jsonl',audit),('field_responses.jsonl',fields),('briefings.jsonl',briefings)]:
        (a.output/name).write_text(''.join(json.dumps(x,allow_nan=False)+'\n' for x in rows))
    report=dict(request_count=len(jobs),field_count=len(fields),briefing_count=len(briefings),statuses={s:sum(x['status']==s for x in audit) for s in sorted({x['status'] for x in audit})},attempt_policy='One attempt, no retries, expected request denominator retained',mode='offline_normalization' if a.attempts else 'external_local_adapter',command=strict(a.command) if a.command else None,job_sha256=digest(a.job.read_bytes()),requests_sha256=digest(payload),executor_sha256=digest(Path(__file__).read_bytes()),artifact_hashes={n:digest((a.output/n).read_bytes()) for n in ('attempts.jsonl','audit.jsonl','field_responses.jsonl','briefings.jsonl')},scope='Execution/parse accounting only; no explanation or forecast grading; adapter metadata must identify actual model/template/settings')
    (a.output/'run_manifest.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))

if __name__=='__main__':main()
