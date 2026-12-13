"""Boundary/date accounting tests, not historical market validation."""
from datetime import date, datetime
import json
from pathlib import Path
import unittest
from prepare_calendar import close_at, prepare, session, target
from evaluate import evaluate


class ScheduledCalendarControls(unittest.TestCase):
    def test_holidays_and_year_boundary_count_after_reference(self):
        self.assertEqual(target(date(2026, 1, 2), 5), date(2026, 1, 9))
        self.assertEqual(target(date(2026, 1, 2), 20), date(2026, 2, 2))
        self.assertEqual(target(date(2026, 12, 4), 20), date(2027, 1, 5))
        self.assertFalse(session(date(2026, 11, 26)))
        self.assertFalse(session(date(2027, 1, 18)))
        with self.assertRaises(ValueError): target(date(2027, 12, 31), 1)
        with self.assertRaises(ValueError): target(date(2026, 1, 2), True)

    def test_early_close_and_dst_are_not_midnight_maturity(self):
        self.assertEqual(close_at(date(2026, 11, 27)).isoformat(), '2026-11-27T13:00:00-05:00')
        self.assertEqual(close_at(date(2026, 10, 9)).isoformat(), '2026-10-09T16:00:00-04:00')
        case = dict(case_id='synthetic', instrument='TEST', reference_session='2026-11-20',
                    reference_regular_close_at='2026-11-20T16:00:00-05:00', forecast_horizons_sessions=[4])
        before = prepare([case], datetime.fromisoformat('2026-11-27T12:59:59-05:00'))
        after = prepare([case], datetime.fromisoformat('2026-11-27T13:00:00-05:00'))
        self.assertEqual(before['targets'][0]['calendar_state'], 'pending_scheduled_close')
        self.assertEqual(after['targets'][0]['calendar_state'], 'scheduled_close_elapsed')
        self.assertFalse(after['targets'][0]['label_qualified'])

    def test_all_expected_cases_no_labels_and_reference_errors_fail(self):
        root = Path(__file__).resolve().parent.parent
        cases = json.loads((root/'model_inputs/cases.json').read_text())
        report = prepare(cases, datetime.fromisoformat('2026-12-13T09:36:03+00:00'))
        self.assertEqual(len(report['targets']), 45)
        self.assertTrue(all(not x['label_qualified'] for x in report['targets']))
        with self.assertRaises(ValueError): prepare(cases + [cases[0]], datetime.fromisoformat('2026-12-13T00:00:00+00:00'))
        with self.assertRaises(ValueError): prepare(cases, datetime(2026, 12, 13))
        bad = dict(cases[0], reference_regular_close_at='2026-01-02T15:00:00-05:00')
        with self.assertRaises(ValueError): prepare([bad], datetime.fromisoformat('2026-12-13T00:00:00+00:00'))

    def test_scoring_rejects_wrong_target_and_future_resolved_labels(self):
        root = Path(__file__).resolve().parent.parent
        cases = json.loads((root/'model_inputs/cases.json').read_text())
        labels = json.loads((root/'evaluator_only/outcomes.template.json').read_text())
        schedule = prepare(cases, datetime.fromisoformat('2026-12-13T09:36:03+00:00'))
        labels[0].update(reference_close=100, source_manifest_id='synthetic')
        labels[0]['horizons'][0].update(status='resolved', expected_target_session='2026-01-09', target_session='2026-01-09', return_decimal=.01, label_qualified=True, label_source_ref='synthetic')
        report = evaluate(cases, [], labels, schedule)
        self.assertEqual(report['forecast_metrics']['5']['resolved'], 1)
        labels[0]['horizons'][0]['target_session'] = '2026-01-12'
        labels[0]['horizons'][0]['expected_target_session'] = '2026-01-12'
        with self.assertRaises(ValueError): evaluate(cases, [], labels, schedule)
        labels[0]['horizons'][0]['target_session'] = '2026-01-09'
        labels[0]['horizons'][0]['expected_target_session'] = '2026-01-09'
        schedule['as_of'] = '2026-01-09T15:59:59-05:00'
        with self.assertRaises(ValueError): evaluate(cases, [], labels, schedule)


if __name__ == '__main__': unittest.main()
