"""Independent arithmetic identities and anti-selection checks; no market/model data."""
from fractions import Fraction
import json
import random
import unittest

from continuous_forecast_metrics import evaluate, levels_contract, score_distribution, unique_object


def row(identifier='a', event='event-a'):
    return {'forecast_id': identifier, 'event_id': event,
            'target_definition_id': 'synthetic_20_session_simple_return_v1',
            'units': 'dimensionless_return', 'nonnegative_target': False,
            'forecast_at': '2026-01-02T21:00:00Z', 'target_at': '2026-02-02T21:00:00Z',
            'baseline_quantiles': {'0.1': -0.2, '0.5': 0, '0.9': 0.2},
            'quantiles': {'0.1': -0.1, '0.5': 0, '0.9': 0.1}, 'outcome': 0.2}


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

    def test_invalid_forecast_cannot_disappear(self):
        a, b = row(), row('b', 'event-b')
        b['quantiles'] = {'0.1': 2, '0.5': 0, '0.9': 1}
        report = evaluate([a, b], (0.1, 0.5, 0.9))
        self.assertEqual(report['resolved_coverage'], 0.5)
        self.assertEqual(report['invalid_reasons'], {'crossing_quantiles': 1})
        self.assertEqual(report['rows'][1]['forecast_with_baseline_fallback'], report['rows'][1]['baseline'])
        self.assertAlmostEqual(report['event_weighted_wis_with_baseline_fallback'],
            (report['rows'][0]['forecast_with_baseline_fallback']['wis'] + report['rows'][1]['baseline']['wis']) / 2)

    def test_event_weighting_not_row_weighting(self):
        a, b, c = row(), row('b'), row('c', 'event-c')
        b['outcome'], c['outcome'] = 0, 2
        report = evaluate([a, b, c], (0.1, 0.5, 0.9))
        losses = [x['forecast_with_baseline_fallback']['wis'] for x in report['rows']]
        expected = ((losses[0] + losses[1]) / 2 + losses[2]) / 2
        self.assertAlmostEqual(report['event_weighted_wis_with_baseline_fallback'], expected)
        reverse = evaluate([c, b, a], (0.1, 0.5, 0.9))
        self.assertAlmostEqual(reverse['event_weighted_wis_with_baseline_fallback'], expected)

    def test_pending_is_not_loss_or_resolved_coverage(self):
        a, b = row(), row('b')
        b['outcome'] = None
        b['quantiles'] = None
        report = evaluate([a, b], (0.1, 0.5, 0.9))
        self.assertEqual((report['pending_outcomes'], report['resolved_rows'], report['resolved_coverage']), (1, 1, 1))
        self.assertIsNone(evaluate([], (0.5,))['event_weighted_skill_with_baseline_fallback'])

    def test_bad_manifest_rejected(self):
        for edit in ({'forecast_id': ''}, {'baseline_quantiles': None}, {'outcome': True},
                     {'outcome': float('nan')}, {'forecast_at': '2026-01-02T21:00:00'},
                     {'target_at': '2026-01-01T21:00:00Z'}, {'nonnegative_target': 'false'}):
            a = row()
            a.update(edit)
            with self.assertRaises((ValueError, TypeError)):
                evaluate([a], (0.1, 0.5, 0.9))
        with self.assertRaises(ValueError):
            evaluate([row(), row()], (0.1, 0.5, 0.9))
        a, b = row(), row('b')
        b['units'] = 'percent'
        with self.assertRaises(ValueError):
            evaluate([a, b], (0.1, 0.5, 0.9))
        with self.assertRaises(ValueError):
            json.loads('{"x":1,"x":2}', object_pairs_hook=unique_object)

    def test_invalid_quantiles_are_reported(self):
        for q in ({'0.1': 0, '.1': 0, '0.5': 1, '0.9': 2},
                  {'0.1': 0, '0.5': True, '0.9': 2},
                  {'0.1': 0, '0.5': 1, '0.9': float('inf')}, {'0.5': 0}, None):
            a = row()
            a['quantiles'] = q
            report = evaluate([a], (0.1, 0.5, 0.9))
            self.assertEqual(report['resolved_coverage'], 0)
            self.assertAlmostEqual(report['event_weighted_skill_with_baseline_fallback'], 0)
        a = row()
        a.update(nonnegative_target=True, baseline_quantiles={'0.1': 0, '0.5': 0.1, '0.9': 0.3})
        self.assertEqual(evaluate([a], (0.1, 0.5, 0.9))['invalid_reasons'], {'negative_nonnegative_target': 1})

    def test_grid_median_and_zero_baseline(self):
        for levels in ((0.1, 0.5, 0.8), (0.1, 0.9), (0.5, 0.5), (True,)):
            with self.assertRaises(ValueError):
                levels_contract(levels)
        a = row()
        a.update(outcome=0, baseline_quantiles={'0.5': 0}, quantiles={'0.5': 0})
        self.assertIsNone(evaluate([a], (0.5,))['event_weighted_skill_with_baseline_fallback'])


if __name__ == '__main__':
    unittest.main()
