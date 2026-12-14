"""Evaluator-owned daily labels/reference and fixed metrics; no model calls.

Usage prepare writes separate evaluator data BEFORE outputs. Usage score reads
frozen candidate outputs afterward; no candidate process may access this store.
"""
import argparse,hashlib,json,math,statistics
from decimal import Decimal,localcontext
from pathlib import Path
from datetime import date
from prepare import cal,schema
from checks import loads,forecast_submission,validate_response,memory,inspect_prior

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write_new(p,d):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x') as f:f.write(json.dumps(d,indent=2,allow_nan=False)+'\n')
def prepare(inputs,source,output):
 requests=[loads(x) for x in (inputs/'requests.jsonl').read_text().splitlines() if x.strip()];rows=[]
 for r in requests:
  packet=json.loads((inputs/r['case_id']/'candidate_price_evidence.json').read_text());sf=source/r['origin_case_id']/'canonical_rows.json';prices={x['session']:x['close'] for x in json.loads(sf.read_text())};ref=r['reference_session'];reference=packet['rows'][-1][4]
  if abs(prices[ref]-reference)>.01:raise ValueError('Evaluator/input price mismatch')
  closes=[x[4] for x in packet['rows']];logs=[math.log(b/a) for a,b in zip(closes[-21:-1],closes[-20:])];sd=statistics.stdev(logs)
  for h in(1,5):
   target=str(cal.target(date.fromisoformat(ref),h));matured=target<='2026-12-11';state='resolved' if matured and target in prices else 'matured_unresolved' if matured else 'pending'
   with localcontext() as c:
    c.prec=40;y=float(Decimal(str(prices[target]))/Decimal(str(prices[ref]))-1) if state=='resolved' else None
   width=1.2815515655446004*sd*math.sqrt(h)
   rows.append({'assessment_id':r['case_id'],'origin_case_id':r['origin_case_id'],'reference_session':ref,'reference_close':reference,'horizon_sessions':h,'target_session':target,'state':state,'return_decimal':y,'source_rows_sha256':sha(sf),'basis':'Yahoo Close, price return excluding dividends/fees; current reconstruction, singlevendor; no independent then-known-byte certification','baseline':{'p_up':.5,'q10':math.exp(-width)-1,'q50':0,'q90':math.exp(width)-1,'method':'zero-median lognormal, trailing20daily logreturn SAMPLE stdev, z1.2815515655446004; not fitted'}})
 d={'condition':'daily_price_only_updates_v1','evaluation_as_of':'2026-12-11T23:59:59-05:00','input_manifest_sha256':sha(inputs/'input_manifest.json'),'evaluator_code_sha256':sha(Path(__file__)),'cases':len(requests),'opportunities':rows,'limits':['Public reused development cases and coordinator outcome exposure','Single vendor reconstructed history; original availability/corporateactioncompleteness unverified','Sequence/regime/horizon dependence; no39independent-observation claims','No executable strategy/fills/costs or trading-edge test']};write_new(output,d);return {'cases':len(requests),'resolved':{str(h):sum(x['state']=='resolved' and x['horizon_sessions']==h for x in rows) for h in(1,5)},'pending':sum(x['state']=='pending' for x in rows)}
def losses(f,y):
 qs=[f[k] for k in ('q10','q50','q90')]
 return {'brier':(f['p_up']-int(y>0))**2,'median_mae':abs(qs[1]-y),'mean_twice_pinball':sum(2*((t*(y-q)) if y>=q else ((1-t)*(q-y))) for t,q in zip((.1,.5,.9),qs))/3,'interval80_contains':int(qs[0]<=y<=qs[2]),'interval80_width':qs[2]-qs[0]}
def score(inputs,run,evaluator,output,original_runs=Path('/Users/sy/AI Workstation Runs/inkling-opencode-development-v4-20261213/runs-v4')):
 if not(run/'OUTPUTS_FROZEN.json').exists():raise ValueError('No output freeze')
 freeze=loads((run/'OUTPUTS_FROZEN.json').read_text())
 for rel,h in freeze['files'].items():
  f=(run/rel).resolve()
  if not f.is_relative_to(run.resolve()) or not f.is_file() or sha(f)!=h:raise ValueError('Frozen output missing/stale')
 ev=loads(evaluator.read_text());requests=[loads(x) for x in (inputs/'requests.jsonl').read_text().splitlines() if x.strip()];ids={r['case_id'] for r in requests};attempts={}
 if ev['input_manifest_sha256']!=sha(inputs/'input_manifest.json'):raise ValueError('Evaluator/input version mismatch')
 for line in (run/'predictions.jsonl').read_text().splitlines():
  a=loads(line)
  if a['case_id']in attempts or a['case_id']not in ids:raise ValueError('Duplicate/unknown attempt')
  attempts[a['case_id']]=a
 results=[];forecast_rows=[];request_index={r['case_id']:r for r in requests}
 for r in requests:
  a=attempts.get(r['case_id']);parsed=None;admission='missing_attempt';review='not_assessed';packet=loads((inputs/r['case_id']/'candidate_price_evidence.json').read_text())
  memory_status='not_checked';mem=None
  try:
   prior_records={}
   for ident in r['prior_history_ids']:
    if ident==r['origin_case_id']:
     old=loads((original_runs/ident/'attempt.json').read_text());reference=inspect_prior(old['raw_output'])['reference']['session']
     # Exact raw is carried; parsing above is identity inspection only, never forecast repair.
     prior_records[ident]={'reference_session':reference,'raw_output':old['raw_output']}
    else:
     old=attempts[ident];prior_records[ident]={'reference_session':request_index[ident]['reference_session'],'raw_output':old['raw_output']}
   expected_memory=memory(r,prior_records);mem=loads((run/r['case_id']/'history_context.json').read_text())
   if mem!=expected_memory:raise ValueError('History differs from exact registered prior outputs')
   memory_status='exact_registered_history_verified'
  except (ValueError,TypeError,KeyError,FileNotFoundError)as e:memory_status=str(e)
  if a and a['execution_status']=='completed' and a['finish_reason']=='stop' and memory_status=='exact_registered_history_verified':
   try:parsed=forecast_submission(a['raw_output'],r,packet,schema());admission='valid_shape_identity_numeric_contract'
   except (ValueError,TypeError,KeyError,OverflowError)as e:admission=str(e)
   if parsed:
    try:
     validate_response(a['raw_output'],r,packet,mem,schema());review='passed_executable_contract_not_truth_certification'
    except (ValueError,TypeError,KeyError,OverflowError,FileNotFoundError)as e:review=str(e)
  elif a:admission=('history_boundary_failure: '+memory_status) if a['execution_status']=='completed' and a['finish_reason']=='stop' else 'execution_'+str(a['execution_status'])+'_'+str(a['finish_reason'])
  result={'assessment_id':r['case_id'],'origin_case_id':r['origin_case_id'],'forecast_admission':admission,'history_boundary':memory_status,'update_review_contract':review,'raw_sha256':hashlib.sha256(a['raw_output'].encode()).hexdigest() if a and type(a.get('raw_output'))is str else None,'horizons':[]}
  for label in [x for x in ev['opportunities'] if x['assessment_id']==r['case_id']]:
   h=label['horizon_sessions'];row={'assessment_id':r['case_id'],'horizon_sessions':h,'state':label['state']}
   if label['state']=='resolved':
    f=next(x for x in parsed['forecasts'] if x['horizon_sessions']==h) if parsed else None;valid=bool(f and f['status']=='estimated');row.update(valid_forecast=valid,fallback_brier=(f['p_up']-int(label['return_decimal']>0))**2 if valid else .25,baseline=losses(label['baseline'],label['return_decimal']))
    if valid:row['model']=losses(f,label['return_decimal']);row['coherence_flag']=(f['p_up']<.5 and f['q50']>0)or(f['p_up']>.5 and f['q50']<0)
   result['horizons'].append(row);forecast_rows.append(row)
  results.append(result)
 summaries={}
 for h in(1,5):
  allrows=[x for x in forecast_rows if x['horizon_sessions']==h];resolved=[x for x in allrows if x['state']=='resolved'];valid=[x for x in resolved if x['valid_forecast']];mean=lambda xs:sum(xs)/len(xs)if xs else None
  summaries[str(h)]={'opportunities':len(allrows),'resolved':len(resolved),'valid_forecasts':len(valid),'coverage':len(valid)/len(resolved)if resolved else None,'pending':sum(x['state']=='pending'for x in allrows),'matured_unresolved':sum(x['state']=='matured_unresolved'for x in allrows),'model_plus_half_fallback_brier':mean([x['fallback_brier']for x in resolved]),'model_valid_only':{k:mean([x['model'][k]for x in valid])for k in('brier','median_mae','mean_twice_pinball','interval80_contains','interval80_width')},'baseline_all_resolved':{k:mean([x['baseline'][k]for x in resolved])for k in('brier','median_mae','mean_twice_pinball','interval80_contains','interval80_width')},'paired_model_minus_baseline_valid_only':{k:mean([x['model'][k]-x['baseline'][k]for x in valid])for k in('brier','median_mae','mean_twice_pinball')}}
 report={'condition':ev['condition'],'scope':'Retrospective reconstructed price-only development diagnostic; no independent/protected/tradingedge claim','expected_assessments':39,'received_attempts':len(attempts),'primary_horizon':1,'forecast_metrics':summaries,'results':results,'artifacts':{'output_freeze_sha256':sha(run/'OUTPUTS_FROZEN.json'),'evaluator_sha256':sha(evaluator),'scorer_sha256':sha(Path(__file__)),'checks_sha256':sha(Path(__file__).with_name('checks.py'))}};write_new(output,report);return {'received':len(attempts),'metrics':summaries}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('mode',choices=['prepare','score']);p.add_argument('--inputs',type=Path,required=True);p.add_argument('--source',type=Path);p.add_argument('--run',type=Path);p.add_argument('--evaluator',type=Path);p.add_argument('--output',type=Path,required=True);a=p.parse_args();print(json.dumps(prepare(a.inputs,a.source,a.output)if a.mode=='prepare'else score(a.inputs,a.run,a.evaluator,a.output),indent=2))
