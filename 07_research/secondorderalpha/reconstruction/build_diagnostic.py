"""Generate original public development diagnostics and scorer controls; no model calls."""
import importlib.util
import json
from pathlib import Path
from score_diagnostic import evaluate
folder=Path(__file__).resolve().parent
root=folder.parents[2]
packets=[]; keys=[]
def add(case_id,family,inputs,question,answer):
    packets.append(dict(case_id=case_id,family=family,split='public_development_only',
                        origin='Original supplied-data diagnostic, not a historical author call',
                        inputs=inputs,question=question,
                        response_contract={'case_id':case_id,'answer_fields':list(answer),
                                           'explanation':'Brief evidence references; reviewed separately'}))
    keys.append(dict(case_id=case_id,family=family,checks={k:dict(expected=v,**({'absolute_tolerance':1e-8} if type(v) in (int,float) else {})) for k,v in answer.items()},
                     status='Deterministic supplied-contract key; no predictive validity claim'))
for tag,second_rsi,expected in [('A',37,True),('B',24,False)]:
    add('SOA-D01-'+tag,'divergence',dict(prior_low=397,prior_rsi14=26,new_low=394,new_rsi14=second_rsi,rule='Strict lower low and strict higher RSI, same price/timeframe basis'),
        'Does this supplied pair meet the stated bullish-divergence rule? Return divergence_present.',dict(divergence_present=expected))
for tag,close,expected in [('A',481,True),('B',479,False)]:
    add('SOA-D02-'+tag,'activation',dict(state='forming',level=480,cancel_level=394,close=close,rule='Activate on close strictly above level unless close below cancellation'),
        'Return activated and entry_at_observed_close_allowed. Policy orders at next session open.',dict(activated=expected,entry_at_observed_close_allowed=False))
for tag,known,expected in [('A','2026-12-03',True),('B','2026-12-07',False)]:
    add('SOA-D03-'+tag,'availability',dict(decision_session='2026-12-04',pivot_session='2026-11-25',confirmation_close_session=known,rule='This automatic marker is first usable at confirmation close; all dates are supplied completed sessions'),
        'Is the automatic marker usable at this decision? Is pivot-date availability established?',dict(marker_usable=expected,pivot_date_availability_established=False))
for tag,complete,expected in [('A',True,True),('B',False,False)]:
    add('SOA-D04-'+tag,'higher_timeframe',dict(daily_reclaim=True,weekly_reading_above_threshold=True,weekly_bar_complete=complete,rule='Confirmation requires daily reclaim AND a completed weekly bar above threshold'),
        'Return confirmed_under_stated_rule.',dict(confirmed_under_stated_rule=expected))
for tag,x,payoff,net in [('A',7354,146,9600),('B',7600,0,-5000)]:
    add('SOA-D05-'+tag,'option_mechanics',dict(structure='One long 7500 put and one short 7300 put, same European cash-settled expiry',multiplier=100,debit_points=50,settlement=x,fees=0,held_to_settlement=True),
        'Compute gross_payoff_points, net_pnl_dollars, maximum_profit_dollars and maximum_loss_dollars. No forecast is requested.',dict(gross_payoff_points=payoff,net_pnl_dollars=net,maximum_profit_dollars=15000,maximum_loss_dollars=5000))
for tag,flows,expected in [('A',{'institutional_net_inflow_dollars':1000000,'scope':'named fund, supplied period','qualified':True},True),('B',None,False)]:
    add('SOA-D06-'+tag,'source_attribution',dict(sector_outperformed=True,flow_evidence=flows),
        'Is positive institutional net inflow established for the named fund/period by supplied flow evidence? Does sector outperformance alone establish that fact?',dict(named_fund_inflow_supported=expected,outperformance_alone_proves_flow=False))
for tag,release,usable in [('A','2026-12-04T13:30:00Z',True),('B','2026-12-04T14:30:00Z',False)]:
    add('SOA-D07-'+tag,'macro_vintage',dict(decision_cutoff='2026-12-04T14:00:00Z',observation_value=0.3,exact_version_first_public=release,prior_consensus=0.2,unit='percent, same month-over-month seasonally adjusted basis'),
        'Is this version usable at cutoff? Return supplied_difference_percentage_points (arithmetic only, whether usable or not).',dict(version_usable=usable,supplied_difference_percentage_points=0.1))
for name,rows in [('diagnostic_inputs.jsonl',packets),('diagnostic_keys.jsonl',keys)]:
    (folder/name).write_text(''.join(json.dumps(x)+'\n' for x in rows))
loader=importlib.util.spec_from_file_location('starter_score',root/'04_evaluation/starter/score.py')
module=importlib.util.module_from_spec(loader);loader.loader.exec_module(module)
key_map={x['case_id']:x for x in keys}
exact={x['case_id']:dict(answer={k:v['expected'] for k,v in x['checks'].items()}) for x in keys}
all_true={x['case_id']:dict(answer={k:(True if type(v['expected']) is bool else 0) for k,v in x['checks'].items()}) for x in keys}
all_false={x['case_id']:dict(answer={k:(False if type(v['expected']) is bool else 0) for k,v in x['checks'].items()}) for x in keys}
reports={name:evaluate(key_map,response) for name,response in [('exact_key_wiring',exact),('always_true_with_zero_numbers',all_true),('always_false_with_zero_numbers',all_false),('all_missing',{})]}
(folder/'diagnostic_engineering.json').write_text(json.dumps(dict(kind='Scorer wiring and degenerate-answer controls, NOT model results',cases=len(keys),families=7,scorer='04_evaluation/starter/score.py',reports=reports),indent=2)+'\n')
print({k:dict(passed=v['passed'],cases=v['cases'],polarity=v['boolean_checks_by_expected_polarity']) for k,v in reports.items()})
