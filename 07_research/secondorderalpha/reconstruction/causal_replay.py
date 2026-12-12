"""Bounded causal development replay. Standard library only; no network/model."""
import argparse
import hashlib
import math
from datetime import date
import json
from pathlib import Path
from reconstruct import rsi
from market_contract import validate_rows, expected_sessions, validate_spec

ROOT = Path(__file__).resolve().parent


def detect(rows, spec):
    """Emit evidence as knowable at each close, never at the pivot's past date."""
    validate_rows(rows)
    validate_spec(spec, len(rows))
    left, right = spec['pivot_left'], spec['pivot_right']
    closes = [float(x['close']) for x in rows]
    lows = [float(x['low']) for x in rows]
    pivots, events = [], []
    for known in range(spec['warmup_sessions'], len(rows)):
        p = known - right
        if p < left:
            continue
        if not all(lows[p] < lows[j] for j in range(p-left, p+right+1) if j != p):
            continue
        current = dict(index=p, session=rows[p]['date'], known_index=known,
                       known_session=rows[known]['date'], low=lows[p],
                       rsi14=rsi(closes[:p+1], spec['rsi_period'], 'wilder'))
        prior = pivots[-1] if pivots else None
        event = dict(id='P-'+rows[p]['date'], pivot=current, prior=prior,
                     eligible=False, reason='no_prior_confirmed_pivot')
        if prior:
            gap = p-prior['index']
            if not spec['prior_pivot_min_sessions'] <= gap <= spec['prior_pivot_max_sessions']:
                event['reason'] = f"prior_pivot_separation_outside_{spec['prior_pivot_min_sessions']}_{spec['prior_pivot_max_sessions']}"
            elif current['rsi14'] is None or prior['rsi14'] is None:
                event['reason'] = 'undefined_rsi'
            elif lows[p] >= prior['low']:
                event['reason'] = 'no_lower_price_low'
            elif current['rsi14'] <= prior['rsi14']:
                event['reason'] = 'no_higher_rsi'
            else:
                event.update(eligible=True, reason='bullish_divergence',
                             level=max(float(x['high']) for x in rows[prior['index']+1:p]),
                             cancel_level=lows[p])
        events.append(event)
        pivots.append(current)
    return events


def run(rows, spec, events, bps):
    """Close decisions -> next open; preserve order/position at sample boundary."""
    validate_rows(rows)
    for key in ('warmup_sessions','holding_sessions','setup_expiry_sessions'):
        if type(spec.get(key)) is not int or spec[key]<1:
            raise ValueError('Invalid replay parameter: '+key)
    if type(bps) not in (int,float) or not math.isfinite(bps) or not 0 <= bps < 10000:
        raise ValueError('Invalid per-side cost')
    if not rows or len(rows) <= spec['warmup_sessions']:
        raise ValueError('Insufficient replay history')
    c = bps/10000
    by_known = {}
    for e in events:
        if e['eligible']:
            by_known.setdefault(e['pivot']['known_index'], []).append(e)
    outcomes, trades, equity = [], [], []
    cash, units, active, position, order = 1.0, 0.0, None, None, None
    invested_sessions = 0
    for i in range(spec['warmup_sessions'], len(rows)):
        row = rows[i]
        if order and order['kind'] == 'exit':
            px = float(row['open'])
            cash = units*px*(1-c)
            units = 0.0
            trades.append(dict(id=position['id'], entry_session=position['entry_session'],
                               entry_open=position['entry_open'], exit_session=row['date'],
                               exit_open=px, reason=order['reason'],
                               return_net=px*(1-c)/(position['entry_open']*(1+c))-1,
                               holding_sessions=i-position['entry_index']))
            position, order = None, None
        elif order and order['kind'] == 'entry':
            px = float(row['open'])
            units = cash/(px*(1+c))
            cash = 0.0
            position = dict(id=order['id'], entry_index=i, entry_session=row['date'],
                            entry_open=px, cancel_level=order['cancel_level'])
            order = None
        if position:
            invested_sessions += 1
            if float(row['close']) < position['cancel_level']:
                order = dict(kind='exit', reason='close_cancellation')
            elif i-position['entry_index']+1 >= spec['holding_sessions']:
                order = dict(kind='exit', reason='holding_limit')
        for e in by_known.get(i, []):
            record = dict(id=e['id'], known_session=row['date'],
                          level=e['level'], cancel_level=e['cancel_level'])
            if active or position or order:
                record['state'] = 'blocked_by_existing_setup_order_or_position'
            else:
                active = dict(record, known_index=i)
                record['state'] = 'forming'
            outcomes.append(record)
        if active:
            state = None
            if float(row['close']) < active['cancel_level']:
                state = 'cancelled_before_entry'
            elif float(row['close']) > active['level']:
                state = 'activated'
                order = dict(kind='entry', id=active['id'], cancel_level=active['cancel_level'])
            elif i-active['known_index'] >= spec['setup_expiry_sessions']:
                state = 'expired_unactivated'
            if state:
                outcomes.append(dict(id=active['id'], known_session=row['date'], state=state))
                active = None
        equity.append(dict(session=row['date'], equity=cash+units*float(row['close'])*(1-c),
                           invested=bool(position)))
    peak, dd = 1.0, 0.0
    for x in equity:
        peak = max(peak, x['equity'])
        dd = min(dd, x['equity']/peak-1)
    start = spec['warmup_sessions']
    passive = float(rows[-1]['close'])*(1-c)/(float(rows[start]['open'])*(1+c))-1
    return dict(cost_per_side_bps=bps, events=outcomes, closed_trades=trades,
                pending=dict(setup=active, position=position, next_open_order=order),
                summary=dict(closed_trades=len(trades),
                             wins=sum(t['return_net'] > 0 for t in trades),
                             marked_total_return=equity[-1]['equity']-1,
                             maximum_marked_drawdown=dd,
                             invested_sessions=invested_sessions,
                             evaluation_sessions=len(equity),
                             passive_same_window_price_return=passive), equity=equity)


def build(instrument='SMH'):
    if instrument not in ('SMH','SPY'):
        raise ValueError('Unsupported registered replay instrument')
    spec = json.loads((ROOT/'replay_spec.json').read_text())
    input_name = 'smh_price_sample.json' if instrument == 'SMH' else 'spy_transfer_sample.json'
    rows = json.loads((ROOT/input_name).read_text())['rows']
    validate_rows(rows, expected_sessions=expected_sessions(), minimum=spec['warmup_sessions']+1)
    validate_spec(spec, len(rows))
    events = detect(rows, spec)
    report = dict(instrument=instrument, kind='Selected-sample causal engineering replay, not trained-model/edge test',
                  hashes={name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest()
                          for name in ('replay_spec.json', input_name, 'causal_replay.py', 'reconstruct.py', 'market_contract.py', 'calendar_check.json')},
                  sample=dict(rows=len(rows), start=rows[0]['date'], end=rows[-1]['date'],
                              evaluation_start=rows[spec['warmup_sessions']]['date']),
                  pivot_opportunities=events,
                  opportunity_counts=dict(all=len(events), eligible=sum(e['eligible'] for e in events)),
                  scenarios=[run(rows, spec, events, b) for b in spec['cost_per_side_bps']],
                  limitations=['Already inspected single-instrument current-version development data',
                               'Independent rule, not the blogger system',
                               'No dividends, financing yield or empirically estimated execution costs',
                               'Daily open/close proxy fills; no intrabar stop or option valuation',
                               'Marked equity includes censored terminal holding; closed trades separate',
                               'No model inference, calibrated forecast score or out-of-sample trading edge'])
    (ROOT/('replay_results.json' if instrument == 'SMH' else 'spy_transfer_results.json')).write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(dict(sample=report['sample'], opportunities=report['opportunity_counts'],
                         summaries=[s['summary'] | {'cost_per_side_bps': s['cost_per_side_bps']} for s in report['scenarios']]), indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--instrument', choices=['SMH', 'SPY'], default='SMH')
    build(parser.parse_args().instrument)
