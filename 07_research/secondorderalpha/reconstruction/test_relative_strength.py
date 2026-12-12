import copy
import json
from pathlib import Path
import unittest
from relative_strength import normalized, paired_ratios

ROOT=Path(__file__).resolve().parent


class RelativeStrengthControls(unittest.TestCase):
    def test_hand_calculation_and_scaling(self):
        self.assertAlmostEqual(normalized([1,2],2),1/3)
        self.assertIsNone(normalized([1,2],3))
        self.assertAlmostEqual(normalized([10,20],2),normalized([1,2],2))

    def test_exact_calendar_and_future_invariance(self):
        a=json.loads((ROOT/'smh_price_sample.json').read_text())['rows']
        b=json.loads((ROOT/'spy_transfer_sample.json').read_text())['rows']
        expected=paired_ratios(a,b,'2026-11-27')
        poisoned=copy.deepcopy(a)
        for row in poisoned:
            if row['date']>'2026-11-27':row['close']=999999
        self.assertEqual(expected,paired_ratios(poisoned,b,'2026-11-27'))
        bad=[r for r in b if r['date']!='2026-11-27']
        with self.assertRaises(ValueError):paired_ratios(a,bad,'2026-11-27')
        with self.assertRaises(ValueError):paired_ratios(a,b,'2026-11-25')
        duplicate=a[:3]+[a[2]]+a[3:]
        with self.assertRaises(ValueError):paired_ratios(duplicate,b,'2026-11-27')


if __name__=='__main__':unittest.main()
