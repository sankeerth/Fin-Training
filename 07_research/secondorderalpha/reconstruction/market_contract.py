"""Strict local data contracts; bounded calendar, not a general exchange engine."""
from datetime import date, timedelta
import math
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parent


def day(value):
    if type(value) is not str or date.fromisoformat(value).isoformat() != value:
        raise ValueError('Canonical ISO date required')
    return value


def number(value):
    if type(value) not in (str, int, float):
        raise ValueError('Numeric price required; bool is invalid')
    try:
        out = float(value)
    except (ValueError, TypeError, OverflowError) as exc:
        raise ValueError('Invalid numeric price') from exc
    if not math.isfinite(out) or out <= 0:
        raise ValueError('Finite positive price required')
    return out


def validate_rows(rows, expected_sessions=None, minimum=1):
    if type(rows) is not list or len(rows) < minimum:
        raise ValueError('Empty or insufficient price history')
    dates = []
    for row in rows:
        if type(row) is not dict or set(row) != {'date','open','high','low','close','volume'}:
            raise ValueError('Unexpected market row schema')
        dates.append(day(row['date']))
        o,h,l,c = [number(row[k]) for k in ('open','high','low','close')]
        v = row['volume']
        if not ((type(v) is int and v >= 0) or
                (type(v) is str and re.fullmatch(r'0|[1-9][0-9]*', v))):
            raise ValueError('Volume must be nonnegative integer or canonical integer string')
        if not l <= min(o,c) <= max(o,c) <= h:
            raise ValueError('Invalid OHLC')
    if dates != sorted(set(dates)):
        raise ValueError('Duplicate or unordered sessions')
    if expected_sessions is not None and dates != expected_sessions:
        raise ValueError('Missing or unexpected sessions against independent calendar')


def expected_sessions(start='2025-01-02', end='2026-12-04'):
    day(start); day(end)
    if not '2025-01-02' <= start <= end <= '2026-12-11':
        raise ValueError('Outside bounded calendar; qualify another calendar first')
    closed = set(json.loads((ROOT/'calendar_check.json').read_text())['closed_weekdays'])
    current, stop = date.fromisoformat(start), date.fromisoformat(end)
    result = []
    while current <= stop:
        if current.weekday() < 5 and current.isoformat() not in closed:
            result.append(current.isoformat())
        current += timedelta(days=1)
    return result


def validate_spec(spec, rows_count=None):
    for key in ('warmup_sessions','pivot_left','pivot_right','setup_expiry_sessions','holding_sessions',
                'rsi_period','prior_pivot_min_sessions','prior_pivot_max_sessions'):
        if type(spec.get(key)) is not int or spec[key] < 1:
            raise ValueError('Positive integer parameter required: '+key)
    if spec['rsi_period'] != 14:
        raise ValueError('This fixed-version replay supports RSI14 only')
    if spec['prior_pivot_min_sessions'] > spec['prior_pivot_max_sessions']:
        raise ValueError('Invalid pivot separation interval')
    if spec['warmup_sessions'] < max(spec['pivot_left']+spec['pivot_right'],spec['rsi_period']):
        raise ValueError('Insufficient indicator/pivot warmup')
    if rows_count is not None and rows_count <= spec['warmup_sessions']:
        raise ValueError('Insufficient replay history after warmup')
    costs = spec.get('cost_per_side_bps')
    if type(costs) is not list or not costs or any(type(c) not in (int,float) or not math.isfinite(c) or not 0 <= c < 10000 for c in costs):
        raise ValueError('Invalid cost scenarios')
