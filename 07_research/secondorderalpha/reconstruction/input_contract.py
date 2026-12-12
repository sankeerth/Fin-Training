"""Fail-closed version1 prompt schemas. Structural validation is not semantic gold."""
from datetime import datetime
import math
import json
from market_contract import day

VERSION = 'soa-input-1.0'
N = 'number'
FLOW = {'institutional_net_inflow_dollars':N,'scope':str,'qualified':bool}
FAMILIES = {
 'divergence':dict(prior_low=N,prior_rsi14=N,new_low=N,new_rsi14=N,rule=str),
 'activation':dict(state=str,level=N,cancel_level=N,close=N,rule=str),
 'availability':dict(decision_session=str,pivot_session=str,confirmation_close_session=str,rule=str),
 'higher_timeframe':dict(daily_reclaim=bool,weekly_reading_above_threshold=bool,weekly_bar_complete=bool,rule=str),
 'option_mechanics':dict(structure=str,multiplier=N,debit_points=N,settlement=N,fees=N,held_to_settlement=bool),
 'source_attribution':dict(sector_outperformed=bool,flow_evidence=(FLOW,type(None))),
 'macro_vintage':dict(decision_cutoff=str,observation_value=N,exact_version_first_public=str,prior_consensus=N,unit=str)}
CONDITIONS = [dict(confirmation_close_above=N,cancellation_close_below=N,meaning=str),
 dict(aggressive_close_above=N,conservative_reported_zone=[N],cancellation_close_below=N),
 dict(repair_close_above=N,near_term_reference_low=N,reported_major_support=[N])]
PRIOR = dict(source_url=str,source_session=str,cancellation_close_below=N,
             thesis=str,version_status=str)
EVIDENCE = dict(schema_version=str,decision_cutoff=str,cutoff_meaning=str,
                mode=str,records=[dict(source_id=str,version_id=str,observation_end=str,
                                      availability_bound=(str,type(None)))])
EPISODE = dict(case_id=str,instrument=str,post_date=str,last_completed_session=str,
 session_close_local=str,temporal_status=str,ohlc=dict(open=N,high=N,low=N,close=N),
 tool_features=dict(SMA20=N,SMA50=N,SMA200=N,RSI_wilder_14=N),questions=[str],
 output_contract=str,study_status=str,conditions=tuple(CONDITIONS),evidence_contract=EVIDENCE)
OPTIONAL = dict(low_pair_observations=[dict(session=str,low=N,RSI_wilder_14=N)],
                intervening_high=dict(session=str,high=N,definition=str),prior_thesis=PRIOR)


def check(value, schema, path='input'):
    if isinstance(schema,tuple):
        for candidate in schema:
            try:check(value,candidate,path);return
            except ValueError:pass
        raise ValueError(path+': no allowed schema matches')
    if isinstance(schema,dict):
        if type(value) is not dict or set(value)!=set(schema):
            raise ValueError(path+': unknown or missing fields')
        for key,child in schema.items():check(value[key],child,path+'.'+key)
    elif isinstance(schema,list):
        if type(value) is not list or not value:raise ValueError(path+': nonempty list required')
        for index,child in enumerate(value):check(child,schema[0],f'{path}[{index}]')
    elif schema==N:
        if type(value) not in (int,float) or not math.isfinite(value):raise ValueError(path+': finite number required')
    elif type(value) is not schema:
        raise ValueError(path+': strict type required')


def timestamp(value):
    try:
        t=datetime.fromisoformat(value.replace('Z','+00:00'))
        if t.utcoffset() is None:raise ValueError('Timezone required')
        return t
    except (ValueError,TypeError,AttributeError) as exc:raise ValueError('Invalid aware timestamp') from exc


def project_elementary(item):
    check(item,dict(case_id=str,family=str,split=str,origin=str,inputs=FAMILIES.get(item.get('family'),{}),
                    question=str,response_contract=dict(case_id=str,answer_fields=[str],explanation=str)))
    if item['family'] not in FAMILIES or item['response_contract']['case_id']!=item['case_id']:
        raise ValueError('Unknown family or response identity mismatch')
    x=item['inputs']
    if item['family']=='availability':
        for field in ('decision_session','pivot_session','confirmation_close_session'):day(x[field])
    if item['family']=='macro_vintage':
        timestamp(x['decision_cutoff']);timestamp(x['exact_version_first_public'])
    # These original hypothetical tasks intentionally include later timestamps to
    # ask whether that observation is usable. They are not historical forecasts.
    return dict(schema_version=VERSION,task_mode='hypothetical_contract_smoke_test_not_forecast',
                inputs=x,question=item['question'],answer_fields=item['response_contract']['answer_fields'])


def project_episode(item):
    if type(item) is not dict:raise ValueError('Episode object required')
    schema=dict(EPISODE,**{k:v for k,v in OPTIONAL.items() if k in item})
    check(item,schema)
    day(item['post_date']);day(item['last_completed_session'])
    ec=item['evidence_contract']
    if ec['schema_version']!=VERSION or ec['mode']!='retrospective_diagnostic_only':
        raise ValueError('Unqualified input contract/mode')
    cutoff=timestamp(ec['decision_cutoff'])
    if item['last_completed_session']>cutoff.date().isoformat():raise ValueError('Future completed session')
    for record in ec['records']:
        if timestamp(record['observation_end'])>cutoff:raise ValueError('Future observation')
        if record['availability_bound'] is not None and timestamp(record['availability_bound'])>cutoff:
            raise ValueError('Evidence availability is later than cutoff')
    if any(v<=0 for v in item['ohlc'].values()) or any(v<=0 for k,v in item['tool_features'].items() if k!='RSI_wilder_14') or not 0<=item['tool_features']['RSI_wilder_14']<=100:
        raise ValueError('Invalid positive prices/averages or RSI range')
    for field in ('conservative_reported_zone','reported_major_support'):
        if field in item['conditions']:
            zone=item['conditions'][field]
            if len(zone)!=2 or not 0<zone[0]<=zone[1]:raise ValueError('Invalid zone bounds')
    if not ec['records']:raise ValueError('Evidence references required')
    for obs in item.get('low_pair_observations',[]):
        day(obs['session'])
        if obs['session']>item['last_completed_session']:raise ValueError('Future low observation')
    for key in ('intervening_high','prior_thesis'):
        if key in item:
            session=item[key]['session' if key=='intervening_high' else 'source_session'];day(session)
            if session>item['last_completed_session']:raise ValueError('Future prior evidence')
    # Projection is explicit as well as schema-checked; executor identities stay out.
    return {key:item[key] for key in tuple(EPISODE)+tuple(OPTIONAL) if key!='case_id' and key in item}


def strict_json(text):
    def unique(pairs):
        result={}
        for key,value in pairs:
            if key in result:raise ValueError("Duplicate JSON field: "+key)
            result[key]=value
        return result
    return json.loads(text,object_pairs_hook=unique,parse_constant=lambda x:(_ for _ in ()).throw(ValueError("Nonfinite JSON")))
