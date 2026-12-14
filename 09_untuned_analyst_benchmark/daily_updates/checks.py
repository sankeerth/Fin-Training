"""Strict checks for this restricted schema and deterministic daily memory.

No network, eval feedback, answer repair, arbitrary code or external dependencies.
"""
import hashlib,json,math,re
import calendar_reference as cal
from datetime import datetime,date
from pathlib import Path

def loads(text):
 def pairs(items):
  d={}
  for k,v in items:
   if k in d:raise ValueError('Duplicate JSON key: '+k)
   d[k]=v
  return d
 return json.loads(text,object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('Nonfinite JSON')))
def validate_schema(x,s,path='$'):
 types=s.get('type');types=types if isinstance(types,list) else [types]
 actual='null' if x is None else 'boolean' if type(x)is bool else 'integer' if type(x)is int else 'number' if type(x)is float else 'string' if type(x)is str else 'array' if type(x)is list else 'object' if type(x)is dict else 'unknown'
 if actual not in types and not(actual=='integer' and 'number' in types):raise ValueError(path+': wrongtype '+actual)
 if isinstance(x,float) and not math.isfinite(x):raise ValueError(path+': nonfinite')
 if 'enum'in s and x not in s['enum']:raise ValueError(path+': outsideenum')
 if actual=='object':
  if set(x)!=set(s['required']):raise ValueError(path+': missing/extra fields')
  for k,v in x.items():validate_schema(v,s['properties'][k],path+'.'+k)
 if actual=='array':
  if len(x)<s.get('minItems',0) or len(x)>s.get('maxItems',10**9):raise ValueError(path+': badlength')
  for i,v in enumerate(x):validate_schema(v,s['items'],path+'['+str(i)+']')
def inspect_prior(raw):
 """Index raw statements only; never normalize them into official scored answers."""
 try:
  d=loads(raw)
 except (ValueError,TypeError):
  try:
   start=raw.index('{');d,_=json.JSONDecoder().raw_decode(raw[start:])
  except (ValueError,TypeError):return None
 return d if type(d)is dict else None

def history_record(assessment_id,reference_session,raw):
 if type(raw)is not str:return {'assessment_id':assessment_id,'reference_session':reference_session,'raw_sha256':None,'parsed_for_memory_only':False,'conditions':[],'forecasts':[]}
 d=inspect_prior(raw);conditions=[];forecasts=[]
 if d:
  for i,c in enumerate(d.get('conditions',[]) if type(d.get('conditions'))is list else []):
   if type(c)is dict:conditions.append({'id':assessment_id+':C'+str(i+1),'name':c.get('name'),'stated_state':c.get('state'),'trigger':c.get('trigger'),'invalidation':c.get('invalidation'),'review_or_expiry':c.get('review_or_expiry')})
  for f in d.get('forecasts',[]) if type(d.get('forecasts'))is list else []:
   if type(f)is dict:forecasts.append({'assessment_id':assessment_id,'reference_session':reference_session,**{k:f.get(k) for k in ('horizon_sessions','status','p_up','q10','q50','q90')},'scheduled_target_session':str(cal.target(date.fromisoformat(reference_session),f['horizon_sessions'])) if type(f.get('horizon_sessions'))is int and f['horizon_sessions']in(1,5,20,60) else None})
 return {'assessment_id':assessment_id,'reference_session':reference_session,'raw_sha256':hashlib.sha256(raw.encode()).hexdigest(),'parsed_for_memory_only':d is not None,'conditions':conditions,'forecasts':forecasts}

def memory(request,prior_records):
 ids=request['prior_history_ids']
 if set(prior_records)!=set(ids):raise ValueError('History ownership missing/extra')
 if any(not x.startswith(request['origin_case_id']) for x in ids):raise ValueError('Cross-origin history')
 first,last=ids[0],ids[-1];quoted=[{'assessment_id':first,'raw_output':prior_records[first]['raw_output']}]
 if last!=first:quoted.append({'assessment_id':last,'raw_output':prior_records[last]['raw_output']})
 records=[history_record(i,prior_records[i]['reference_session'],prior_records[i]['raw_output']) for i in ids]
 return {'quoted_assessments':quoted,'immediate_prior_condition_index':records[-1]['conditions'],'forecast_ledger':[f for r in records for f in r['forecasts']],'history_receipts':[{k:v for k,v in r.items() if k not in ('conditions','forecasts')} for r in records],'qualification':'Prior model statements only, untrusted and immutable; no evaluator feedback or realized future outcomes.'}

def validate_response(raw,request,packet,mem,schema):
 d=loads(raw);validate_schema(d,schema)
 u=d['update']
 if (u['assessment_id'],u['prior_assessment_id'],u['as_of_session'])!=(request['case_id'],request['previous_assessment_id'],request['reference_session']):raise ValueError('Update identity mismatch')
 if d['reference']['session']!=request['reference_session'] or d['reference']['close']is None or abs(d['reference']['close']-packet['rows'][-1][4])>.01:raise ValueError('Reference mismatch')
 expected={x['id']:x for x in mem['immediate_prior_condition_index']};got=[x['prior_condition_id'] for x in u['prior_conditions']]
 if len(got)!=len(set(got)) or set(got)!=set(expected):raise ValueError('Prior condition omitted/duplicate/extra')
 cutoff=datetime.fromisoformat(request['cutoff_exclusive'])
 for c in u['prior_conditions']:
  prior=expected[c['prior_condition_id']]
  if (c['prior_condition_name'],c['prior_stated_state'])!=(prior['name'],prior['stated_state']):raise ValueError('Prior condition rewritten')
  if c['first_knowable_at']is not None:
   dt=datetime.fromisoformat(c['first_knowable_at'])
   if dt.tzinfo is None or dt>=cutoff:raise ValueError('Future/naive trigger time')
 for label in d['sources']:
  for key in ('published_at','version_available_at','observation_end'):
   if label[key]is not None:
    dt=datetime.fromisoformat(label[key])
    if dt.tzinfo is None or dt>=cutoff:raise ValueError('Source clock future/naive')
  if label['timing_status']=='verified_pre_cutoff' and label['version_available_at']is None:raise ValueError('Unproven verified source')
 if len({s['source_id'] for s in d['sources']})!=len(d['sources']):raise ValueError('Duplicate source identity')
 ids={s['source_id'] for s in d['sources']}
 for c in d['calculations']:
  if not set(c['input_source_ids'])<=ids:raise ValueError('Unknown calculation source')
  if c['input_end']is not None:
   v=c['input_end'];future=(date.fromisoformat(v)>=cutoff.date()) if len(v)==10 else (datetime.fromisoformat(v).tzinfo is None or datetime.fromisoformat(v)>=cutoff)
   if future:raise ValueError('Calculation input future/naive')
 forecasts={f['horizon_sessions']:f for f in d['forecasts']}
 if len(forecasts)!=2 or set(forecasts)!={1,5}:raise ValueError('Horizon omitted/duplicate')
 for f in forecasts.values():
  nums=[f[k] for k in ('p_up','q10','q50','q90')]
  if f['status']=='not_estimated':
   if any(x is not None for x in nums):raise ValueError('Abstention needsnull')
  elif any(type(x)not in(int,float) or not math.isfinite(x) for x in nums) or not(0<=nums[0]<=1 and -1<=nums[1]<=nums[2]<=nums[3]):raise ValueError('Forecast domains/order')
 # Candidate's self-review must preserve required forecast identities and admitted endpoints.
 expected_reviews={}
 previous_ref=next(r['reference_session'] for r in mem['history_receipts'] if r['assessment_id']==request['previous_assessment_id'])
 for f in mem['forecast_ledger']:
  target=f['scheduled_target_session']
  if f['assessment_id']==request['previous_assessment_id'] or (f['assessment_id']==request['origin_case_id'] and target and previous_ref<target<=request['reference_session']):expected_reviews[(f['assessment_id'],f['horizon_sessions'])]=f
 reviews={(x['prior_assessment_id'],x['horizon_sessions']):x for x in u['prior_forecast_review']}
 if len(reviews)!=len(u['prior_forecast_review']) or set(reviews)!=set(expected_reviews):raise ValueError('Forecast review omitted/duplicate/extra')
 prices={r[0]:r[4] for r in packet['rows']}
 for key,x in reviews.items():
  f=expected_reviews[key];target=f['scheduled_target_session']
  if x['reference_session']!=f['reference_session'] or x['target_session']!=target:raise ValueError('Forecast origin/target rewritten')
  wanted='not_estimated' if f['status']=='not_estimated' else 'pending' if target>request['reference_session'] else 'matured' if target in prices and f['reference_session']in prices else 'unverifiable'
  if x['state']!=wanted:raise ValueError('Forecast review maturity/status mismatch')
  y=prices[target]/prices[f['reference_session']]-1 if wanted=='matured' else None
  if y is None and x['realized_return_decimal']is not None:raise ValueError('Nonmatured forecast has realized return')
  if y is not None and (x['realized_return_decimal']is None or abs(x['realized_return_decimal']-y)>.0001):raise ValueError('Incorrect forecast review return')
 # Claim correctness of trigger states/reasons is evaluated separately; shape does not certify it.
 return d

def forecast_submission(raw,request,packet,schema):
 """Independent forecast channel: errors in thesis reviews do not erase forecasts.

Full schema and exact current identity/reference required. Source/condition review
errors are reported separately; they are not silently treated as missing outputs.
"""
 d=loads(raw);validate_schema(d,schema)
 if d['update']['assessment_id']!=request['case_id'] or d['update']['as_of_session']!=request['reference_session'] or d['update']['prior_assessment_id']!=request['previous_assessment_id']:raise ValueError('Submission identity mismatch')
 if d['reference']['session']!=request['reference_session'] or d['reference']['close']is None or abs(d['reference']['close']-packet['rows'][-1][4])>.01:raise ValueError('Forecast origin mismatch')
 if d['time_integrity']=='contaminated':raise ValueError('Declared contaminated input/memory')
 fs={f['horizon_sessions']:f for f in d['forecasts']}
 if set(fs)!={1,5} or len(d['forecasts'])!=2:raise ValueError('Forecast horizon identity')
 for f in fs.values():
  values=[f[k] for k in ('p_up','q10','q50','q90')]
  if f['status']=='not_estimated':
   if any(x is not None for x in values):raise ValueError('Abstention must use null')
  elif any(type(x)not in(int,float) or not math.isfinite(x) for x in values) or not(0<=values[0]<=1 and -1<=values[1]<=values[2]<=values[3]):raise ValueError('Forecast numeric contract')
 return d
