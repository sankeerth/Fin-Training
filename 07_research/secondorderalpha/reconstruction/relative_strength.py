"""Small predeclared relative-strength identification test; no forecast optimization."""
from datetime import date
import hashlib
import math
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent


def normalized(ratios, n):
    if len(ratios)<n:
        return None
    return ratios[-1]/(sum(ratios[-n:])/n)-1


def paired_ratios(stock, benchmark, cutoff):
    for rows in (stock,benchmark):
        past=[r for r in rows if r['date']<=cutoff]
        dates=[r['date'] for r in past]
        if dates!=sorted(set(dates)):
            raise ValueError('Duplicate or unordered historical sessions')
        if any(not math.isfinite(float(r['close'])) or float(r['close'])<=0 for r in past):
            raise ValueError('Positive finite close required')
    a={r['date']:r for r in stock if r['date']<=cutoff}
    b={r['date']:r for r in benchmark if r['date']<=cutoff}
    if list(a)!=list(b) or cutoff not in a:
        raise ValueError('Exact matched ordered sessions required; no silent intersection')
    daily=[(day,float(a[day]['close'])/float(b[day]['close'])) for day in a]
    weekly={}
    for day,value in daily:
        iso=date.fromisoformat(day).isocalendar()
        weekly[(iso.year,iso.week)]=(day,value)
    # These two identification targets are Fridays. Other weekdays are not
    # silently allowed to stand in for a completed week.
    if date.fromisoformat(cutoff).weekday()!=4:
        raise ValueError('This bounded weekly contract requires a Friday cutoff')
    return daily,list(weekly.values())


def build():
    stock=json.loads((ROOT/'smh_price_sample.json').read_text())['rows']
    benchmark=json.loads((ROOT/'spy_transfer_sample.json').read_text())['rows']
    targets=json.loads((ROOT/'chart_targets.json').read_text())['targets']
    results=[]
    for target in targets:
        if 'relative_strength_panel' not in target:continue
        daily,weekly=paired_ratios(stock,benchmark,target['session'])
        candidates={f'daily_{n}':normalized([r[1] for r in daily],n) for n in (52,200,252)}
        candidates['weekly_52']=normalized([r[1] for r in weekly],52)
        results.append(dict(session=target['session'],target=target['relative_strength_panel'],
                            daily_rows=len(daily),completed_week_rows=len(weekly),
                            candidates={name:dict(raw=value,raw_residual=value-target['relative_strength_panel'],
                                                  matches_four_decimal_display=abs(value-target['relative_strength_panel'])<=0.00005,
                                                  percent_scaled=100*value,
                                                  percent_residual=100*value-target['relative_strength_panel'])
                                        for name,value in candidates.items() if value is not None}))
    report=dict(kind='Public development settings identification, benchmark unverified',
                hashes={name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in
                        ('relative_strength.py','design.json','chart_targets.json','smh_price_sample.json','spy_transfer_sample.json')},
                results=results,limits=['SPY benchmark not confirmed author input','Two snapshots and fixed candidates only',
                                       'Repository price basis/upstream unresolved','No private-script identity or forecast skill established'])
    (ROOT/'relative_strength_results.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(results,indent=2))


if __name__=='__main__':build()
