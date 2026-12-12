"""Reproduce declared indicator candidates from a bounded local SMH sample.

No network, model, trainer, order simulation, or candidate search beyond design.json.
"""
import hashlib
import json
import math
from pathlib import Path
from market_contract import validate_rows, expected_sessions, day, number

ROOT = Path(__file__).resolve().parent


def sma(values, n):
    return sum(values[-n:]) / n if len(values) >= n else None


def ema(values, n):
    if len(values) < n:
        return None
    value = sum(values[:n]) / n
    alpha = 2 / (n + 1)
    for current in values[n:]:
        value += alpha * (current - value)
    return value


def rsi(values, n, smoothing):
    if len(values) <= n:
        return None
    changes = [b - a for a, b in zip(values, values[1:])]
    gains = [max(x, 0) for x in changes]
    losses = [max(-x, 0) for x in changes]
    if smoothing == 'cutler':
        gain, loss = sma(gains, n), sma(losses, n)
    elif smoothing == 'wilder':
        gain, loss = sum(gains[:n]) / n, sum(losses[:n]) / n
        for g, l in zip(gains[n:], losses[n:]):
            gain = (gain * (n - 1) + g) / n
            loss = (loss * (n - 1) + l) / n
    else:
        raise ValueError('Unknown RSI smoothing')
    if gain == loss == 0:
        return None  # Constant series is explicitly undefined in this contract.
    return 100 if loss == 0 else 100 - 100 / (1 + gain / loss)


def features(rows, asof):
    day(asof)
    dates = [day(r['date']) for r in rows]
    if dates != sorted(set(dates)):
        raise ValueError('Duplicate or unordered feature rows')
    for row in rows:
        number(row['close'])
    past = [r for r in rows if r['date'] <= asof]
    if not past or past[-1]['date'] != asof:
        raise ValueError('Missing requested session')
    closes = [float(r['close']) for r in past]
    output = {f'{kind}{n}': fn(closes, n)
              for kind, fn in [('SMA', sma), ('EMA', ema)]
              for n in (20, 50, 200)}
    output.update({f'RSI_{smooth}_{n}': rsi(closes, n, smooth)
                   for smooth in ('wilder', 'cutler') for n in (7, 9, 14, 21)})
    return {'session': asof, 'rows_available': len(past),
            'last_input_date': past[-1]['date'], 'values': output}


def build():
    data = json.loads((ROOT / 'smh_price_sample.json').read_text())
    rows = data['rows']
    validate_rows(rows, expected_sessions=expected_sessions(), minimum=201)
    dates = [r['date'] for r in rows]
    targets = json.loads((ROOT / 'chart_targets.json').read_text())['targets']
    report = []
    for target in targets:
        day = target['session']
        result = features(rows, day)
        row = next(r for r in rows if r['date'] == day)
        result['quote_residuals'] = {k: float(row[k]) - target[k]
                                     for k in ('open', 'high', 'low', 'close')}
        result['ma_residuals'] = {
            f'{kind}{n}': result['values'][f'{kind}{n}'] - target[f'ma{n}_candidate']
            for kind in ('SMA', 'EMA') for n in (20, 50, 200)}
        result['sma_nearest_displayed_value'] = {
            f'SMA{n}': min(
                ({'display_field': f'ma{j}_candidate',
                  'residual': result['values'][f'SMA{n}'] - target[f'ma{j}_candidate']}
                 for j in (20, 50, 200)), key=lambda x: abs(x['residual']))
            for n in (20, 50, 200)}
        result['corrected_mapping_sma_residuals'] = {name:result['values'][name]-target[field] for name,field in target['display_to_indicator_mapping'].items()}
        result['rsi_residuals'] = ({k: v - target['rsi']
                                   for k, v in result['values'].items()
                                   if k.startswith('RSI_') and v is not None}
                                  if target['rsi'] is not None else {})
        # One fixed five-observed-session descriptive outcome; not a fill/forecast.
        pos = dates.index(day)
        future = rows[pos + 1:pos + 6]
        result['outcome_5_observed_sessions'] = (
            {'status': 'available_in_sample', 'end_session': future[-1]['date'],
             'price_return': float(future[-1]['close']) / float(row['close']) - 1,
             'next_open_session': future[0]['date'],
             'next_open': float(future[0]['open']),
             'maximum_high': max(float(x['high']) for x in future),
             'minimum_low': min(float(x['low']) for x in future),
             'closes': [{'date': x['date'], 'close': float(x['close'])} for x in future]}
            if len(future) == 5 else {'status': 'not_available_in_selected_snapshot',
                                      'observed_future_rows': len(future)})
        report.append(result)
    output = {'kind': 'development indicator reconstruction and descriptive outcomes',
              'instrument': 'SMH', 'source_revision': data['selected_revision'],
              'code_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'input_sha256': hashlib.sha256((ROOT / 'smh_price_sample.json').read_bytes()).hexdigest(),
              'dependency_hashes': {name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in ('market_contract.py','calendar_check.json')},
              'chart_target_sha256': hashlib.sha256((ROOT / 'chart_targets.json').read_bytes()).hexdigest(),
              'results': report,
              'limits': ['Selected current source revision is not original-vintage evidence',
                         'Adjustment/source lineage unresolved; bounded date-set check exists, not a general calendar/feed audit',
                         'Observed-session outcomes do not silently certify no missing sessions',
                         'No model, policy backtest, fills, options returns or edge estimate']}
    (ROOT / 'calculation_results.json').write_text(json.dumps(output, indent=2) + '\n')
    for item in report:
        print(item['session'], 'MA residuals', {k: round(v, 5) for k, v in item['ma_residuals'].items()})
        print('RSI', {k: round(v, 5) for k, v in item['rsi_residuals'].items()})
        print('Outcome', item['outcome_5_observed_sessions'])


if __name__ == '__main__':
    build()
