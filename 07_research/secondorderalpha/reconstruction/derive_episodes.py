"""Derive public packets/keys/outcomes separately; no network or model calls."""
import argparse
import copy
import hashlib
import json
from pathlib import Path
from reconstruct import features
from market_contract import validate_rows, expected_sessions
from input_contract import project_episode, strict_json

ROOT=Path(__file__).resolve().parent

def digest(name):return hashlib.sha256((ROOT/name).read_bytes()).hexdigest()
def load(name):return strict_json((ROOT/name).read_text())

def condition_targets(packet):
    c=packet['ohlc']['close'];conditions=packet['conditions'];result={}
    rules={'confirmation_close_above':('confirmation_met',lambda x:c>x),
           'aggressive_close_above':('aggressive_confirmation_met',lambda x:c>x),
           'cancellation_close_below':('cancellation_met',lambda x:c<x),
           'repair_close_above':('repair_confirmation_met',lambda x:c>x),
           'near_term_reference_low':('below_recent_reference_low',lambda x:c<x)}
    for field,(name,fn) in rules.items():
        if field in conditions:
            result[name]={'expected':fn(conditions[field]),'evidence_fields':['ohlc.close','conditions.'+field]}
    if 'intervening_high' in packet:
        result['strict_intervening_high_confirmation_met']={'expected':c>packet['intervening_high']['high'],'evidence_fields':['ohlc.close','intervening_high.high']}
    if 'conservative_reported_zone' in conditions:
        result['conservative_rule_status']={'expected':'not_uniquely_specified','acceptable':['zone is not one unique Boolean trigger','close is below the whole supplied zone'],'evidence_fields':['ohlc.close','conditions.conservative_reported_zone']}
    result['inherited_cancellation_met']=dict(expected=c<packet['prior_thesis']['cancellation_close_below'] if 'prior_thesis' in packet else 'not_supplied',evidence_fields=['ohlc.close','prior_thesis.cancellation_close_below'] if 'prior_thesis' in packet else [],acceptable_missing_evidence='not_supplied; do not recover a threshold from another request')
    result['expiry_status']=dict(expected='not_supplied',evidence_fields=[],acceptable=['No expiry rule/deadline supplied; do not infer expired from price alone'])
    return result


def derive():
    sample=load('smh_price_sample.json');rows=sample['rows'];dates=[r['date'] for r in rows]
    expected=expected_sessions()
    validate_rows(rows,expected_sessions=expected,minimum=201)
    calendar=load('calendar_check.json')
    if calendar['expected_sessions']!=len(expected) or calendar['observed_sessions']!=len(rows) or calendar['missing_expected']!=sorted(set(expected)-set(dates)) or calendar['unexpected']!=sorted(set(dates)-set(expected)):
        raise ValueError('Stale derived calendar summary')
    calculations=load('calculation_results.json')
    for name,expected in dict(calculations['dependency_hashes'],**{'reconstruct.py':calculations['code_sha256'],'smh_price_sample.json':calculations['input_sha256'],'chart_targets.json':calculations['chart_target_sha256']}).items():
        if digest(name)!=expected:raise ValueError('Rebuild stale calculations first: '+name)
    calc={r['session']:r for r in calculations['results']}
    packets=[];keys=[];outcomes=[]
    for annotation in load('episode_spec.json')['episodes']:
        p=copy.deepcopy(annotation);day=p['last_completed_session'];row=rows[dates.index(day)]
        p['ohlc']={k:float(row[k]) for k in ('open','high','low','close')}
        f=features(rows,day)['values'];p['tool_features']={k:f[k] for k in ('SMA20','SMA50','SMA200','RSI_wilder_14')}
        if 'low_pair_observations' in p:
            for obs in p['low_pair_observations']:
                obs['low']=float(rows[dates.index(obs['session'])]['low']);obs['RSI_wilder_14']=features(rows,obs['session'])['values']['RSI_wilder_14']
            a,b=[x['session'] for x in p['low_pair_observations']]
            between=[x for x in rows if a<x['date']<b];peak=max(between,key=lambda x:float(x['high']))
            p['intervening_high']=dict(session=peak['date'],high=float(peak['high']),definition='Maximum intraday high strictly between specified low sessions')
        project_episode(p);packets.append(p)
        keys.append(dict(case_id=p['case_id'],close_above_sma={k:p['ohlc']['close']>f[k] for k in ('SMA20','SMA50','SMA200')},RSI_wilder_14=f['RSI_wilder_14'],condition_targets=condition_targets(p),required_limitations=['No confirmed historical source-version availability','No numeric forecast probability from chart state alone','No option P&L without contract/quotes','No identity inference for custom script from appearance'],verified_scope='Arithmetic and supplied-condition checks only; free-form explanation not independently adjudicated'))
        o=copy.deepcopy(calc[day]['outcome_5_observed_sessions'])
        if o['status']=='available_in_sample':
            o['next_open_to_end_quote_return']=float(rows[dates.index(o['end_session'])]['close'])/o['next_open']-1
            o['return_limit']='Descriptive quote ratios, no fills, costs or strategy. Prior Friday close predates Sunday publication.'
        outcomes.append(dict(case_id=p['case_id'],independence_status='Separate file and pipeline role only; same researcher constructed this development fixture; no independent custody claim',outcome=o))
    # Outcome-aware condition audit is deliberately not a model-visible answer key.
    audit={}
    for p,o in zip(packets,outcomes):
        after=o['outcome'].get('closes',[]);c=p['conditions'];item={'asof_condition_targets':condition_targets(p)}
        for field in ('confirmation_close_above','aggressive_close_above','cancellation_close_below','repair_close_above'):
            if field in c:item['later_'+field]=[x['date'] for x in after if (x['close']<c[field] if 'below' in field else x['close']>c[field])]
        item['outcome_status']=o['outcome']['status'];audit[p['case_id']]=item
    audit['evaluation_limits']=['Public selected development conditions, not a preregistered strategy','No language-model inference; separate bounded mechanical replay exists without qualified edge','Article Monday wording versus exact intervening-high definition remains unresolved; no invented unique zone trigger']
    # Retained parsed source response is the follow-up input, not its rendered report.
    access=load('later_snapshot_access.json');source=access['bounded_price_followup'];all_later=source['response']['rows'];overlap=all_later[0]
    if overlap!=rows[dates.index(overlap['date'])]:raise ValueError('Follow-up overlap mismatch')
    later=all_later[1:];validate_rows(later,expected_sessions=expected_sessions('2026-12-07','2026-12-10'))
    final=packets[-1];last=later[-1]
    follow=copy.deepcopy(load('episode_spec.json')['followup_annotations'])
    follow.update(access_sha256=digest('later_snapshot_access.json'),source_revision=source['selected_revision'],overlap_date=overlap['date'],overlap_all_fields_match_original=True,later_sessions=later,through_session=last['date'],observed_future_sessions=len(later),conditions={'close_above_480':[x['date'] for x in later if float(x['close'])>final['conditions']['repair_close_above']],'close_below_frozen_Dec4_low_437_0675':[x['date'] for x in later if float(x['close'])<final['conditions']['near_term_reference_low']],'low_at_or_below_400':[x['date'] for x in later if float(x['low'])<=400],'close_below_prior_divergence_low_393_88':[x['date'] for x in later if float(x['close'])<final['prior_thesis']['cancellation_close_below']]},descriptive_quote_returns={'Dec4_close_to_Dec10_close':float(last['close'])/final['ohlc']['close']-1,'Dec7_open_to_Dec10_close':float(last['close'])/float(later[0]['open'])-1})
    return {'development_packets.json':packets,'development_keys.json':keys,'development_outcomes.json':outcomes,'condition_audit.json':audit,'later_followup_results.json':follow}


def build(check_only=False):
    generated=derive()
    for name,value in generated.items():
        text=json.dumps(value,indent=2)+'\n'
        if check_only:
            if (ROOT/name).read_text()!=text:raise ValueError('Stale episode artifact: '+name)
        else:(ROOT/name).write_text(text)
    dependencies=('derive_episodes.py','episode_spec.json','calculation_results.json','reconstruct.py','market_contract.py','input_contract.py','smh_price_sample.json','chart_targets.json','calendar_check.json','later_snapshot_access.json')
    manifest=dict(kind='Separate public development derivations; not independent custody',hashes={n:digest(n) for n in dependencies},outputs={n:digest(n) for n in generated},canonical_rows_sha256=hashlib.sha256(json.dumps(load('smh_price_sample.json')['rows'],sort_keys=True,separators=(',',':')).encode()).hexdigest(),raw_byte_limit='Canonical row hash is not original HTTP response bytes; missing old raw bodies cannot be retroactively recovered')
    text=json.dumps(manifest,indent=2)+'\n'
    if check_only:
        if (ROOT/'episode_derivation_manifest.json').read_text()!=text:raise ValueError('Stale episode dependency manifest')
    else:(ROOT/'episode_derivation_manifest.json').write_text(text)
    print('Episode artifacts verified' if check_only else 'Episode artifacts derived; no model calls')

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--check',action='store_true');build(parser.parse_args().check)
