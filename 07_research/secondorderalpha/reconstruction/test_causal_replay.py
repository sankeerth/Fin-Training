import copy
import json
import unittest
from pathlib import Path
from causal_replay import detect, run, validate_rows

ROOT = Path(__file__).resolve().parent


def bars(prices):
    return [dict(date=f'2026-01-{i+1:02}', open=p, high=p+1, low=p-1,
                 close=p, volume=1) for i, p in enumerate(prices)]


class ReplayControls(unittest.TestCase):
    def setUp(self):
        self.spec = json.loads((ROOT/'replay_spec.json').read_text())
        self.rows = json.loads((ROOT/'smh_price_sample.json').read_text())['rows']

    def test_every_prefix_preserves_known_events(self):
        full = detect(self.rows, self.spec)
        for end in range(201, len(self.rows)+1):
            self.assertEqual(detect(self.rows[:end], self.spec),
                             [e for e in full if e['pivot']['known_index'] < end])
        for event in full:
            self.assertEqual(event['pivot']['known_index']-event['pivot']['index'], 5)

    def test_all_prefixes_preserve_decisions_and_completed_trades(self):
        events = detect(self.rows, self.spec)
        full = run(self.rows, self.spec, events, 10)
        for end in range(201, len(self.rows)+1):
            prefix = self.rows[:end]
            result = run(prefix, self.spec, detect(prefix, self.spec), 10)
            cutoff = prefix[-1]['date']
            self.assertEqual(result['events'], [e for e in full['events'] if e['known_session'] <= cutoff])
            self.assertEqual(result['closed_trades'], [t for t in full['closed_trades'] if t['exit_session'] <= cutoff])

    def test_future_poison_does_not_change_past_events(self):
        end = 410
        poisoned = copy.deepcopy(self.rows)
        for row in poisoned[end:]:
            row.update(open=999998, low=999997, high=999999, close=999998)
        self.assertEqual(detect(self.rows[:end], self.spec),
                         [e for e in detect(poisoned, self.spec) if e['pivot']['known_index'] < end])

    def test_no_pivots_in_monotonic_series(self):
        spec = dict(self.spec, warmup_sessions=15)
        self.assertEqual(detect(bars(list(range(10, 40))), spec), [])

    def test_malformed_market_rows_rejected(self):
        for mutation in ('duplicate', 'nonfinite', 'bad_ohlc'):
            rows = bars([9, 10, 11])
            if mutation == 'duplicate':
                rows[1]['date'] = rows[0]['date']
            elif mutation == 'nonfinite':
                rows[1]['close'] = float('nan')
            else:
                rows[1]['high'] = 2
            with self.assertRaises(ValueError):
                validate_rows(rows)

    def event(self, level=10, cancel=5):
        return dict(id='fixture', eligible=True, pivot={'known_index': 1},
                    level=level, cancel_level=cancel)

    def test_next_open_fill_cost_and_holding_limit(self):
        spec = dict(self.spec, warmup_sessions=1, setup_expiry_sessions=2, holding_sessions=2)
        # Activation at index1 close11; entry index2 open20; exit decision index3;
        # exit index4 open30, never earlier close or next day's already-known price.
        result = run(bars([9, 11, 20, 21, 30]), spec, [self.event()], 10)
        trade = result['closed_trades'][0]
        self.assertEqual((trade['entry_open'], trade['exit_open']), (20, 30))
        self.assertAlmostEqual(trade['return_net'], 30*.999/(20*1.001)-1)
        self.assertEqual(trade['holding_sessions'], 2)

    def test_cancellation_precedes_entry_and_terminal_is_pending(self):
        spec = dict(self.spec, warmup_sessions=1)
        cancelled = run(bars([9, 4, 12]), spec, [self.event()], 0)
        self.assertEqual(cancelled['closed_trades'], [])
        self.assertEqual(cancelled['events'][-1]['state'], 'cancelled_before_entry')
        pending = run(bars([9, 11]), spec, [self.event()], 0)
        self.assertEqual(pending['pending']['next_open_order']['kind'], 'entry')
        self.assertEqual(pending['closed_trades'], [])

    def test_expiry_blocking_and_open_position_censoring(self):
        spec = dict(self.spec, warmup_sessions=1, setup_expiry_sessions=2, holding_sessions=2)
        expired = run(bars([9, 9, 9, 9, 9]), spec, [self.event(level=100)], 0)
        self.assertEqual(expired['events'][-1]['state'], 'expired_unactivated')
        second = dict(self.event(), id='second', pivot={'known_index': 2})
        result = run(bars([9, 11, 20]), spec, [self.event(), second], 0)
        self.assertIsNotNone(result['pending']['position'])
        self.assertEqual(result['events'][-1]['state'], 'blocked_by_existing_setup_order_or_position')
        self.assertEqual(result['closed_trades'], [])

    def test_no_same_session_retroactive_trade(self):
        spec = dict(self.spec, warmup_sessions=1)
        rows = bars([9, 11, 20, 4, 3])
        rows[2]['low'] = 1  # Intraday breach is not this close-only policy's exit.
        result = run(rows, spec, [self.event()], 0)
        trade = result['closed_trades'][0]
        self.assertEqual(trade['entry_open'], 20)
        self.assertEqual(trade['exit_open'], 3)
        self.assertEqual(trade['reason'], 'close_cancellation')


if __name__ == '__main__':
    unittest.main()
