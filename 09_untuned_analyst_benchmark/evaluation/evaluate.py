"""Small retrospective forecast checker. Standard library; never fetches/calls a model.

Analysis requires separate outcome-blind claim review. Labels are evaluator-owned.
Missing/invalid predictions stay visible; pending labels never become zero returns.
"""
import argparse
from datetime import date, datetime
import hashlib
import json
import math
from pathlib import Path

ROOT=Path(__file__).resolve().parent.parent
HORIZONS=(5,20,60)
BASIS='split_neutral_price_ex_dividends'
TOP={'analysis_markdown','data_status','time_integrity','reference','sources','calculations','conditions','forecasts','limitations'}

def unique(pairs):
    result={}
    for k,v in pairs:
        if k in result:raise ValueError('Duplicate JSON key: '+k)
        result[k]=v
    return result

def loads(text):return json.loads(text,object_pairs_hook=unique,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('Nonfinite JSON')))
def numeric(v):return type(v) in (int,float) and math.isfinite(v)
def aware(s):
    if type(s) is not str:raise ValueError('Timestamp must be string')
    t=datetime.fromisoformat(s.replace('Z','+00:00'))
    if t.utcoffset() is None:raise ValueError('Timezone missing')
    return t

def indexed(rows,expected,label):
    result={}
    for r in rows:
        if type(r) is not dict or r.get('case_id') not in expected:raise ValueError('Unknown/unidentified '+label+' ID')
        if r['case_id'] in result:raise ValueError('Duplicate '+label+' ID')
        result[r['case_id']]=r
    return result


def parse_attempt(attempt,case):
    if attempt is None:return None,'missing_attempt'
    if attempt.get('execution_status')!='completed':return None,attempt.get('execution_status','invalid_execution_status')
    raw=attempt.get('raw_output')
    if type(raw) is not str:return None,'missing_raw_output'
    if attempt.get('finish_reason')!='stop':return None,'truncated_or_unknown_finish'
    try:
        p=loads(raw)
        if type(p) is not dict or set(p)!=TOP:raise ValueError('Unexpected output fields')
        if type(p['analysis_markdown']) is not str or p['data_status'] not in ('sufficient','partial','unavailable') or p['time_integrity'] not in ('verified','unverified','contaminated'):raise ValueError('Invalid status/prose')
        for field in ('sources','calculations','conditions','forecasts','limitations'):
            if type(p[field]) is not list:raise ValueError('Expected list: '+field)
        if not all(type(x) is str for x in p['limitations']):raise ValueError('Limitations must be strings')
        ref=p['reference']
        if type(ref) is not dict or set(ref)!={'session','close','price_basis'} or ref['session']!=case['reference_session'] or ref['price_basis']!=BASIS:raise ValueError('Reference identity/basis mismatch')
        if ref['close'] is not None and (not numeric(ref['close']) or ref['close']<=0):raise ValueError('Invalid reference price')
        cutoff=aware(case['cutoff_exclusive'])
        source_ids=set()
        for source in p['sources']:
            fields={'source_id','url','published_at','version_available_at','observation_end','timing_status','usage'}
            if type(source) is not dict or set(source)!=fields:raise ValueError('Invalid source contract')
            if not all(type(source[k]) is str for k in ('source_id','url','usage')) or not source['source_id'] or source['source_id'] in source_ids:raise ValueError('Invalid/duplicate source identity')
            source_ids.add(source['source_id'])
            if source['timing_status'] not in ('verified_pre_cutoff','reconstructed_history','unknown'):raise ValueError('Invalid timing status')
            for key in ('published_at','version_available_at','observation_end'):
                if source[key] is not None and aware(source[key])>=cutoff:return None,'post_cutoff_source'
            if source['timing_status']=='verified_pre_cutoff' and source['version_available_at'] is None:raise ValueError('Verified source requires availability evidence')
        for calculation in p['calculations']:
            fields={'name','formula','parameters','input_source_ids','input_end','value','status'}
            if type(calculation) is not dict or set(calculation)!=fields:raise ValueError('Invalid calculation contract')
            if type(calculation['name']) is not str or calculation['status'] not in ('computed','unavailable'):raise ValueError('Invalid calculation identity/status')
            if type(calculation['formula']) is not str and not (calculation['status']=='unavailable' and calculation['formula'] is None):raise ValueError('Invalid calculation formula')
            refs=calculation['input_source_ids']
            if type(refs) is not list or any(type(x) is not str or x not in source_ids for x in refs):raise ValueError('Unknown calculation input source')
            end=calculation['input_end']
            if end is not None:
                if type(end) is not str:raise ValueError('Calculation input end must be ISO date/timestamp or null')
                if len(end)==10:
                    if date.fromisoformat(end)>=cutoff.date():return None,'post_cutoff_calculation_input'
                elif aware(end)>=cutoff:return None,'post_cutoff_calculation_input'
        for condition in p['conditions']:
            fields={'name','trigger','invalidation','review_or_expiry','state','evidence_refs'}
            if type(condition) is not dict or set(condition)!=fields:raise ValueError('Invalid condition contract')
            if type(condition['name']) is not str or condition['state'] not in ('active','forming','cancelled','expired','unknown'):raise ValueError('Invalid condition name/state')
            if type(condition['evidence_refs']) is not list or any(type(x) is not str for x in condition['evidence_refs']):raise ValueError('Invalid condition evidence references')
        if p['time_integrity']=='contaminated':return None,'declared_time_contamination'
        forecasts={}
        for f in p['forecasts']:
            if type(f) is not dict or set(f)!={'horizon_sessions','status','p_up','q10','q50','q90'}:raise ValueError('Invalid forecast fields')
            h=f['horizon_sessions']
            if type(h) is not int or h not in HORIZONS or h in forecasts:raise ValueError('Invalid/duplicate horizon')
            if f['status']=='not_estimated':
                if any(f[k] is not None for k in ('p_up','q10','q50','q90')):raise ValueError('Abstention must use null numbers')
            elif f['status']=='estimated':
                if not all(numeric(f[k]) for k in ('p_up','q10','q50','q90')):raise ValueError('Forecast numeric types')
                if not 0<=f['p_up']<=1 or not -1<=f['q10']<=f['q50']<=f['q90']:raise ValueError('Forecast domains/order')
                if ref['close'] is None:raise ValueError('Estimated forecast needs actual reference')
            else:raise ValueError('Invalid estimate status')
            forecasts[h]=f
        if set(forecasts)!=set(HORIZONS):raise ValueError('All horizons required')
        p['forecasts_by_horizon']=forecasts
        return p,'valid_contract_self_report_not_source_certification'
    except (ValueError,TypeError,KeyError,OverflowError) as exc:
        return None,'parse_or_contract_failure: '+str(exc)


def evaluate(cases,attempts,outcomes,calendar=None):
    ids={c['case_id'] for c in cases}
    if len(ids)!=len(cases):raise ValueError('Duplicate expected case ID')
    predictions=indexed(attempts,ids,'attempt');labels=indexed(outcomes,ids,'outcome')
    scheduled={}
    if calendar is not None:
        for x in calendar['targets']:
            key=(x['case_id'],x['horizon_sessions'])
            if key in scheduled:raise ValueError('Duplicate calendar opportunity')
            scheduled[key]=x
        if set(scheduled)!={(cid,h) for cid in ids for h in HORIZONS}:raise ValueError('Calendar must retain all expected opportunities')
        for c in cases:
            for h in HORIZONS:
                s=scheduled[(c['case_id'],h)]
                if s['instrument']!=c['instrument'] or s['reference_session']!=c['reference_session']:raise ValueError('Calendar instrument/reference mismatch')
    # Outcome ownership, not candidate coverage, defines resolved denominators.
    results=[];horizon_rows={h:[] for h in HORIZONS};pending={h:{} for h in HORIZONS}
    for c in cases:
        cid=c['case_id'];attempt=predictions.get(cid);p,status=parse_attempt(attempt,c)
        o=labels.get(cid)
        if o is None:raise ValueError('Evaluator outcome record missing: '+cid)
        if o['reference_price_basis']!=BASIS or o['input_audit_status'] not in ('not_reviewed','passed','failed','unverifiable'):raise ValueError('Invalid evaluator basis/audit')
        hs={}
        for x in o['horizons']:
            h=x['horizon_sessions']
            if type(h) is not int or h not in HORIZONS or h in hs:raise ValueError('Evaluator horizon identity')
            hs[h]=x
        if set(hs)!=set(HORIZONS):raise ValueError('Evaluator must retain all horizons')
        row=dict(case_id=cid,response_status=status,input_audit_status=o['input_audit_status'],raw_output_sha256=hashlib.sha256(attempt['raw_output'].encode()).hexdigest() if attempt and type(attempt.get('raw_output')) is str else None,horizons=[])
        # A necessary consistency check; keep marginal losses and denominators unchanged.
        row['forecast_coherence_issues']=[]
        if p:
            for h,f in p['forecasts_by_horizon'].items():
                if f['status']=='estimated' and ((f['p_up']<.5 and f['q50']>0) or (f['p_up']>.5 and f['q50']<0)):
                    row['forecast_coherence_issues'].append(dict(horizon_sessions=h,issue='p_up conflicts with median sign',p_up=f['p_up'],q50=f['q50']))
        for h,x in hs.items():
            state=x['status']
            if state not in ('not_collected','pending','matured_unresolved','unresolvable','resolved'):raise ValueError('Invalid outcome state')
            if calendar is not None:
                s=scheduled[(cid,h)]
                if x.get('expected_target_session') is not None and x['expected_target_session']!=s['scheduled_target_session']:raise ValueError('Label differs from independent scheduled target')
                if state=='resolved' and (aware(s['scheduled_regular_close_at'])>aware(calendar['as_of']) or x.get('expected_target_session')!=s['scheduled_target_session']):raise ValueError('Resolved label has pending/mismatched scheduled close')
            if state!='resolved':
                pending[h][state]=pending[h].get(state,0)+1
                if x.get('return_decimal') is not None:raise ValueError('Unresolved label must not carry scored value')
                row['horizons'].append(dict(horizon_sessions=h,label_status=state,scored=False));continue
            if x.get('label_qualified') is not True or not x.get('label_source_ref') or not o.get('source_manifest_id'):raise ValueError('Unqualified resolved label')
            if not x.get('expected_target_session') or x['target_session']!=x['expected_target_session'] or x['target_session']<=c['reference_session']:raise ValueError('Target-session mismatch')
            y=x['return_decimal'];r=o['reference_close'];tol=o['reference_tolerance']
            if not numeric(y) or y < -1 or not numeric(r) or r<=0 or not numeric(tol) or tol<0:raise ValueError('Invalid evaluator return/reference')
            f=p['forecasts_by_horizon'][h] if p else None
            valid=bool(p and f['status']=='estimated' and abs(p['reference']['close']-r)<=tol and o['input_audit_status']!='failed')
            prob=f['p_up'] if valid else 0.5
            entry=dict(case_id=cid,horizon_sessions=h,label_status='resolved',valid_forecast=valid,brier=(prob-float(y>0))**2,fallback_used=not valid,input_audited=o['input_audit_status']=='passed',reference_match=bool(p and p['reference']['close'] is not None and abs(p['reference']['close']-r)<=tol))
            if valid:
                q=[f['q10'],f['q50'],f['q90']]
                entry.update(median_absolute_error=abs(q[1]-y),mean_twice_pinball=sum(2*((tau*(y-v)) if y>=v else ((1-tau)*(v-y))) for tau,v in zip((.1,.5,.9),q))/3,interval80_contains=y>=q[0] and y<=q[2],interval80_width=q[2]-q[0])
            horizon_rows[h].append(entry);row['horizons'].append(entry)
        results.append(row)
    summaries={}
    for h,rows in horizon_rows.items():
        valid=[x for x in rows if x['valid_forecast']];audited=[x for x in valid if x['input_audited']]
        mean=lambda items,key:sum(x[key] for x in items)/len(items) if items else None
        summaries[str(h)]=dict(resolved=len(rows),valid_forecasts=len(valid),coverage=len(valid)/len(rows) if rows else None,fallback_count=len(rows)-len(valid),unresolved=pending[h],standalone_valid_only_brier=mean(valid,'brier'),model_plus_fixed_half_fallback_brier=mean(rows,'brier'),fixed_half_reference_brier=0.25 if rows else None,input_audited_forecasts=len(audited),input_audited_valid_only_brier=mean(audited,'brier'),median_mae_valid_only=mean(valid,'median_absolute_error'),mean_twice_pinball_valid_only=mean(valid,'mean_twice_pinball'),interval80_empirical_coverage_valid_only=mean(valid,'interval80_contains'),interval80_mean_width_valid_only=mean(valid,'interval80_width'))
    return dict(scope='Retrospective public convenience diagnostic; no blind-history, independence,profitability or trained-model claim',expected_cases=len(cases),received_attempts=len(predictions),primary_horizon_sessions=20,scheduled_target_check='checked_against_supplied_calendar' if calendar is not None else 'not_checked',forecast_metrics=summaries,analysis_score='Separate manual rubric; never inferred from JSON validity or return direction',limits=['Case overlap and common regime prevent treating15 as independent samples','Fixed0.5 is a transparent fallback/reference, not a strong market forecast baseline','Valid-only metrics must accompany coverage; fallback score describes model plus fallback','An evaluator qualified label/input flag is a recorded judgment, not automatic source verification','No confidence interval or promotion threshold inferred from this starter','Scheduled calendar checks do not certify actual special closures or index print availability'],results=results)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--predictions',type=Path,required=True);parser.add_argument('--outcomes',type=Path,required=True)
    parser.add_argument('--cases',type=Path,default=ROOT/'model_inputs/cases.json');parser.add_argument('--output',type=Path)
    parser.add_argument('--calendar',type=Path,help='Evaluator-owned scheduled targets; required by real-run protocol')
    a=parser.parse_args();cases=loads(a.cases.read_text());outcomes=loads(a.outcomes.read_text())
    attempts=[loads(x) for x in a.predictions.read_text().splitlines() if x.strip()]
    calendar=loads(a.calendar.read_text()) if a.calendar else None
    report=evaluate(cases,attempts,outcomes,calendar)
    report['file_hashes']={name:hashlib.sha256(path.read_bytes()).hexdigest() for name,path in [('cases',a.cases),('predictions',a.predictions),('outcomes',a.outcomes),('scorer',Path(__file__))]}
    if a.calendar:report['file_hashes']['scheduled_calendar']=hashlib.sha256(a.calendar.read_bytes()).hexdigest()
    text=json.dumps(report,indent=2,allow_nan=False)+'\n'
    if a.output:
        if a.output.exists():raise ValueError('Choose a new report file; preserve prior runs')
        a.output.write_text(text)
    else:print(text)

if __name__=='__main__':main()
