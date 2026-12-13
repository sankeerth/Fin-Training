"""Evaluator-only scheduled targets; no prices, outcomes or candidate calls.

Bounded 2026-2027 US cash-equity regular-session schedule. These are planned
sessions, not an audit of unexpected closures, security halts or index prints.
"""
import argparse
from datetime import date, datetime, time, timedelta
import hashlib
import json
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
NY = ZoneInfo('America/New_York')
START, END = date(2026, 1, 1), date(2027, 12, 31)
HOLIDAYS = frozenset('''2026-01-01 2026-01-19 2026-02-16 2026-04-03
2026-05-25 2026-06-19 2026-07-03 2026-09-07 2026-11-26 2026-12-25
2027-01-01 2027-01-18 2027-02-15 2027-03-26 2027-05-31 2027-06-18
2027-07-05 2027-09-06 2027-11-25 2027-12-24'''.split())
EARLY = frozenset(('2026-11-27', '2026-12-24', '2027-11-26'))
SOURCES = [
    'https://ir.theice.com/press/news-details/2025/NYSE-Group-Announces-2026-2027-and-2028-Holiday-and-Early-Closings-Calendar/default.aspx',
    'https://www.nyse.com/trade/hours-calendars',
    'https://www.nasdaq.com/market-activity/stock-market-holiday-schedule',
]


def session(day):
    if not START <= day <= END:
        raise ValueError('Outside qualified scheduled-calendar years 2026-2027')
    return day.weekday() < 5 and day.isoformat() not in HOLIDAYS


def close_at(day):
    if not session(day):
        raise ValueError('Not a scheduled regular session: ' + str(day))
    return datetime.combine(day, time(13 if day.isoformat() in EARLY else 16), NY)


def target(reference, horizon):
    if type(horizon) is not int or horizon <= 0:
        raise ValueError('Horizon must be a positive integer')
    if not session(reference):
        raise ValueError('Reference is not a scheduled session')
    day = reference
    remaining = horizon
    while remaining:
        day += timedelta(days=1)
        if session(day):
            remaining -= 1
    return day


def prepare(cases, as_of):
    if as_of.tzinfo is None or as_of.utcoffset() is None:
        raise ValueError('As-of needs an explicit timezone')
    seen, rows = set(), []
    for case in cases:
        if case['case_id'] in seen:
            raise ValueError('Duplicate case ID')
        seen.add(case['case_id'])
        reference = date.fromisoformat(case['reference_session'])
        registered_close = datetime.fromisoformat(case['reference_regular_close_at'])
        if registered_close.tzinfo is None or registered_close != close_at(reference):
            raise ValueError('Reference close differs from scheduled cash-equity close')
        horizons = case['forecast_horizons_sessions']
        if len(set(horizons)) != len(horizons):
            raise ValueError('Duplicate horizon')
        for horizon in horizons:
            day = target(reference, horizon)
            closing = close_at(day)
            rows.append(dict(case_id=case['case_id'], instrument=case['instrument'],
                reference_session=str(reference), horizon_sessions=horizon,
                scheduled_target_session=str(day), scheduled_regular_close_at=closing.isoformat(),
                calendar_state='scheduled_close_elapsed' if closing <= as_of else 'pending_scheduled_close',
                label_qualified=False))
    return dict(schema_version='scheduled-calendar-1', as_of=as_of.isoformat(),
        scope='Scheduled cash-equity dates only; no prices, market outcomes or model results',
        source_urls=SOURCES, schedule_inspected_on='2026-12-13',
        supported_years=[2026, 2027], unexpected_closure_audit='not_completed',
        limits=['Reconcile actual special closures before qualifying labels',
                'Security halts and terminal events require separate checks',
                'SPX official index close/print and option settlement are not certified by an equity calendar',
                'Elapsed scheduled close does not establish data availability or a resolved label'],
        targets=rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cases', type=Path, default=ROOT/'model_inputs/cases.json')
    parser.add_argument('--as-of', required=True, help='ISO timestamp with explicit UTC offset')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    output = args.output.resolve()
    if output.is_relative_to(ROOT/'model_inputs'):
        raise ValueError('Evaluator schedule must not be written into candidate inputs')
    if output.exists():
        raise FileExistsError('Refusing to overwrite existing schedule')
    report = prepare(json.loads(args.cases.read_text()), datetime.fromisoformat(args.as_of))
    report['hashes'] = dict(cases_sha256=hashlib.sha256(args.cases.read_bytes()).hexdigest(),
                           calendar_code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open('x') as handle:
        handle.write(json.dumps(report, indent=2) + '\n')
    print(json.dumps(dict(output=str(output), targets=len(report['targets']),
                         qualified_labels=0)))


if __name__ == '__main__':
    main()
