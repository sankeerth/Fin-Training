"""Wrap an existing raw response for evaluation; never invokes a model."""
import argparse
import hashlib
import json
from pathlib import Path
from evaluate import loads

ROOT=Path(__file__).resolve().parent.parent

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--case-id',required=True);p.add_argument('--raw',type=Path)
    p.add_argument('--status',choices=['completed','timeout','refusal','adapter_error'],required=True)
    p.add_argument('--finish',choices=['stop','length','unknown'],default='unknown')
    p.add_argument('--output',type=Path,required=True)
    a=p.parse_args();ids={c['case_id'] for c in loads((ROOT/'model_inputs/cases.json').read_text())}
    if a.case_id not in ids:raise ValueError('Unknown case ID')
    if a.status=='completed' and a.raw is None:raise ValueError('Completed attempt needs exact raw file')
    prior=[loads(x) for x in a.output.read_text().splitlines() if x.strip()] if a.output.exists() else []
    if any(x['case_id']==a.case_id for x in prior):raise ValueError('Duplicate case; preserve prior attempt, do not silently retry')
    raw=a.raw.read_bytes() if a.raw else None
    row=dict(case_id=a.case_id,execution_status=a.status,finish_reason=a.finish,raw_output=raw.decode('utf-8') if raw is not None else None,raw_file_sha256=hashlib.sha256(raw).hexdigest() if raw is not None else None)
    with a.output.open('a') as f:f.write(json.dumps(row,allow_nan=False)+'\n')
    print('Recorded '+a.case_id+'; no model call')

if __name__=='__main__':main()
