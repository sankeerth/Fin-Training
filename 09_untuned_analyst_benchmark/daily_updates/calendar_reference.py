"""Bounded scheduled-session reference copied from registered calendar control.
No prices, labels, model answers or outcome collection. Unexpected closures not audited.
"""
from datetime import date,datetime,time,timedelta
from zoneinfo import ZoneInfo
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

