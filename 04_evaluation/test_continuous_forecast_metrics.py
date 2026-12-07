"""Independent arithmetic identities and anti-selection checks; no market/model data."""
from fractions import Fraction
import json
import random
import unittest

from continuous_forecast_metrics import evaluate, levels_contract, score_distribution, unique_object


class ContinuousDiagnostics(unittest.TestCase):
    def test_independent_exact_interval_example(self):
        score = score_distribution({0.1: -0.1, 0.5: 0, 0.9: 0.1}, 0.2, (0.1, 0.5, 0.9))
        # Hand-derived: width=1/5, outside penalty=1, weighted median=1/10.
        expected = (Fraction(1, 10) + Fraction(1, 10) * Fraction(6, 5)) / Fraction(3, 2)
        self.assertAlmostEqual(score['wis'], float(expected))
        self.assertAlmostEqual(score['intervals'][0]['interval_score'], 1.2)
        self.assertEqual(score['intervals'][0]['covered'], 0)
        centered = score_distribution({0.1: -0.1, 0.5: 0, 0.9: 0.1}, 0, (0.1, 0.5, 0.9))
        self.assertAlmostEqual(centered['wis'], float(Fraction(1, 75)))

    def test_pinned_scoringutils_external_fixture(self):
        # Independently authored abstract units, not financial-return outcomes.
        # EpiForecasts/scoringutils ef0293c965bb05a0c263695b2e6c179b3a5929e3,
        # tests/testthat/test-metrics-quantile.R lines 407-482, median counted once.
        levels = (.1, .25, .5, .75, .9)
        values = [(-1, 0, 1, 2, 3), (-2, 1, 2, 2, 4), (-2, 0, 3, 3, 4)]
        expected = (Fraction(9, 25), Fraction(767, 50), Fraction(957, 50))
        for observed, quantiles, target in zip((1, -15, 22), values, expected):
            actual = score_distribution(dict(zip(levels, quantiles)), observed, levels)
            self.assertAlmostEqual(actual['wis'], float(target))
        # The upstream optional double-median convention differs: 0.3 vs 0.36.

    def test_wis_pinball_identity_affine_units_and_reflection(self):
        rng = random.Random(1947)
        levels = (0.05, 0.1, 0.5, 0.9, 0.95)
        for _ in range(100):
            values = sorted(rng.uniform(-3, 3) for _ in levels)
            p = dict(zip(levels, values))
            y = rng.uniform(-5, 5)
            base = score_distribution(p, y, levels)
            self.assertAlmostEqual(base['wis'], 2 * base['mean_pinball'])
            shifted = score_distribution({t: 100 + 7 * p[t] for t in levels}, 100 + 7 * y, levels)
            self.assertAlmostEqual(shifted['wis'], 7 * base['wis'])
            reflected = dict(zip(levels, [-x for x in reversed(values)]))
            self.assertAlmostEqual(score_distribution(reflected, -y, levels)['wis'], base['wis'])

    def test_crossings_and_missing_forecasts_remain_in_denominator(self):
        from test_forecast_ledger import fixtures
        o,y,p=fixtures('quantile')
        p[1]['quantiles']={'0.1':2,'0.5':0,'0.9':1}
        report=evaluate(o,y,p,(.1,.5,.9))
        self.assertEqual(report['resolved_coverage'],.5)
        self.assertEqual(report['invalid_reasons'],{'crossing_quantiles':1})
        self.assertEqual(report['rows'][1]['system_with_fallback_loss'],report['rows'][1]['baseline_loss'])

    def test_grouping_and_row_order(self):
        from test_forecast_ledger import fixtures
        o,y,p=fixtures('quantile',3)
        o['records'][1]['event_id']=o['records'][0]['event_id']
        report=evaluate(o,y,p,(.1,.5,.9))
        losses=[r['system_with_fallback_loss'] for r in report['rows']]
        self.assertAlmostEqual(report['event_weighted']['system_with_baseline_fallback_loss'],
                               ((losses[0]+losses[1])/2+losses[2])/2)
        p.reverse();o['records'].reverse();y['records'].reverse()
        self.assertEqual(report['event_weighted'],evaluate(o,y,p,(.1,.5,.9))['event_weighted'])

    def test_outcome_snapshot_controls_pending(self):
        from test_forecast_ledger import fixtures
        o,y,p=fixtures('quantile')
        y['as_of']='2026-01-02T22:00:00Z'
        y['records'][1]=dict(forecast_id='case-1',status='not_yet_mature',outcome=None)
        r=evaluate(o,y,p,(.1,.5,.9))
        self.assertEqual(r['outcome_status_counts']['not_yet_mature'],1)
        self.assertEqual(r['resolved_rows'],1)

    def test_bad_bounds_and_json_rejected(self):
        from test_forecast_ledger import fixtures
        o,y,p=fixtures('quantile');o['target_contract']['lower_bound']=2;o['target_contract']['upper_bound']=1
        with self.assertRaises(ValueError):evaluate(o,y,p,(.1,.5,.9))
        with self.assertRaises(ValueError):json.loads('{"x":1,"x":2}',object_pairs_hook=unique_object)

    def test_invalid_quantiles_are_reported(self):
        from test_forecast_ledger import fixtures
        for q in ({'0.1':0,'.1':0,'0.5':1,'0.9':2},
                  {'0.1':0,'0.5':True,'0.9':2},
                  {'0.1':0,'0.5':1,'0.9':float('inf')},{'0.5':0},None):
            o,y,p=fixtures('quantile');p[0]['quantiles']=q
            report=evaluate(o,y,p,(.1,.5,.9))
            self.assertEqual(report['resolved_coverage'],.5)
            self.assertEqual(report['rows'][0]['system_with_fallback_loss'],report['rows'][0]['baseline_loss'])

    def test_grid_median_and_zero_baseline(self):
        from test_forecast_ledger import fixtures
        for levels in ((.1,.5,.8),(.1,.9),(.5,.5),(True,)):
            with self.assertRaises(ValueError):levels_contract(levels)
        o,y,p=fixtures('quantile',1)
        y['records'][0]['outcome']=0
        o['records'][0]['baseline_quantiles']={'0.5':0};p[0]['quantiles']={'0.5':0}
        self.assertIsNone(evaluate(o,y,p,(.5,))['session_weighted']['system_with_baseline_fallback_skill'])


if __name__=='__main__':
    unittest.main()
