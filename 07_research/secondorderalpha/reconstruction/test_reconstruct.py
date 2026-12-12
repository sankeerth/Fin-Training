"""Small numerical/leakage controls for the local reconstruction, not model evals."""
import unittest

from reconstruct import ema, features, rsi, sma


class ReconstructionTests(unittest.TestCase):
    def test_known_arithmetic_and_smoothing_difference(self):
        self.assertEqual(sma([1, 2, 3, 4], 3), 3)
        self.assertAlmostEqual(ema([1, 2, 3], 2), 2.5)
        self.assertAlmostEqual(rsi([1, 2, 1, 2], 2, 'wilder'), 75)
        self.assertAlmostEqual(rsi([1, 2, 1, 2], 2, 'cutler'), 50)

    def test_warmup_constant_and_monotonic_series(self):
        self.assertIsNone(sma([1, 2], 3))
        self.assertIsNone(ema([1, 2], 3))
        self.assertIsNone(rsi([1, 2], 2, 'wilder'))
        self.assertIsNone(rsi([2, 2, 2, 2], 2, 'wilder'))
        self.assertEqual(rsi([1, 2, 3, 4], 2, 'wilder'), 100)
        self.assertEqual(rsi([4, 3, 2, 1], 2, 'wilder'), 0)

    def test_appended_future_cannot_change_past_features(self):
        rows = [{'date': f'2025-{i // 28 + 1:02}-{i % 28 + 1:02}',
                 'close': str(100 + i % 9 + i / 10)} for i in range(225)]
        cutoff = rows[209]['date']
        prefix = features(rows[:210], cutoff)
        self.assertEqual(prefix, features(rows, cutoff))
        self.assertEqual(prefix, features(rows[:210] +
                                         [{'date': '2026-01-01', 'close': '999999'}], cutoff))

    def test_price_scale_invariance_and_missing_session(self):
        values = [100 + (i % 7) for i in range(40)]
        self.assertAlmostEqual(rsi(values, 14, 'wilder'),
                               rsi([x * 4 for x in values], 14, 'wilder'))
        with self.assertRaises(ValueError):
            features([{'date': '2026-01-01', 'close': '10'}], '2026-01-02')


if __name__ == '__main__':
    unittest.main()
