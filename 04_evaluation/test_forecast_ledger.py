"""Synthetic adversarial checks of independent denominators and paired scores."""
import copy
import json
import unittest
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta
from pathlib import Path
from forecast_ledger import join, unique_object
from forecast_metrics import evaluate
from continuous_forecast_metrics import evaluate as quantile_evaluate
from compare_forecasts import compare


def fixtures(kind='binary', n=2):
    contract = dict(kind=kind, target_definition_id='invented_one_session_v1', units='binary' if kind=='binary' else 'simple_return',
                    horizon_sessions=1, price_basis='synthetic_close_no_actions', calendar_id='invented_sessions',
                    lower_bound=0 if kind=='binary' else -1, upper_bound=1 if kind=='binary' else None)
    opportunities = dict(schema_version='1.1', ledger_id='synthetic-only', custodian='opportunity-role',
                         frozen_at='2025-12-01T00:00:00Z', evaluation_mode='prospective', target_contract=contract, records=[])
    outcomes = dict(schema_version='1.1', ledger_id='synthetic-only', custodian='outcome-role',
                    as_of='2026-03-01T00:00:00Z', records=[])
    predictions = []
    for i in range(n):
        day = i+1
        identifier = f'case-{i}'
        opportunities['records'].append(dict(forecast_id=identifier, event_id=f'event-{i}', instrument_id='SYNTHETIC',
            session_key=f'2026-01-{day:02}', forecast_at=f'2026-01-{day:02}T20:00:00Z',
            target_at=f'2026-01-{day+1:02}T20:00:00Z', mature_at=f'2026-01-{day+1:02}T21:00:00Z',
            inputs=[dict(input_id='synthetic-input', first_available_at='2025-12-01T00:00:00Z',
                         available_no_later_than='2025-12-01T00:00:00Z',
                         ingestion_delay_seconds=0, usable_from='2025-12-01T00:00:00Z',
                         content_sha256='0'*64, availability_basis='invented test assertion')],
            **({'baseline_probability':.5} if kind=='binary' else {'baseline_quantiles':{'0.1':-.2,'0.5':0,'0.9':.2}})))
        outcomes['records'].append(dict(forecast_id=identifier, status='resolved', outcome=1 if i%2==0 else 0,
                                       resolved_at=f'2026-01-{day+1:02}T21:00:00Z'))
        predictions.append(dict(forecast_id=identifier, **({'probability':1} if kind=='binary' else
                                {'quantiles':{'0.1':-.1,'0.5':0,'0.9':.1}})))
    return opportunities, outcomes, predictions


class IndependentLedgerTests(unittest.TestCase):
    def test_omission_keeps_denominator_and_fails_gate(self):
        o, y, p = fixtures()
        full = evaluate(o,y,p)
        omitted = evaluate(o,y,p[:1])
        self.assertEqual(full['session_weighted']['system_with_baseline_fallback_skill'], -1)
        self.assertEqual(omitted['resolved_rows'], 2)
        self.assertEqual(omitted['resolved_coverage'], .5)
        self.assertEqual(omitted['missing_resolved_predictions'], 1)
        self.assertFalse(omitted['coverage_gate_passed'])
        self.assertEqual(omitted['session_weighted']['system_with_baseline_fallback_skill'], .5)

    def test_submissions_cannot_mark_pending_or_supply_baseline(self):
        for field, value in [('outcome',None),('status','not_yet_mature'),('baseline_probability',1),('target_at','2099')]:
            o,y,p=fixtures();p[1][field]=value
            with self.assertRaises(ValueError):evaluate(o,y,p)

    def test_unknown_duplicate_and_empty_ids_rejected(self):
        for mutation in ('extra','duplicate','empty'):
            o,y,p=fixtures()
            if mutation=='extra':p.append(dict(forecast_id='unknown',probability=.5))
            if mutation=='duplicate':p.append(p[0])
            if mutation=='empty':p[0]['forecast_id']=''
            with self.assertRaises(ValueError):evaluate(o,y,p)

    def test_outcome_denominator_and_maturity(self):
        o,y,p=fixtures();y['records'].pop()
        with self.assertRaises(ValueError):evaluate(o,y,p)
        o,y,p=fixtures();y['records'][1].update(status='not_yet_mature',outcome=None)
        with self.assertRaises(ValueError):evaluate(o,y,p)
        y['records'][1].update(status='matured_unresolved',reason='provider has not resolved')
        r=evaluate(o,y,p)
        self.assertEqual(r['outcome_status_counts']['matured_unresolved'],1)
        self.assertEqual(r['total_opportunities'],2)

    def test_pending_uses_evaluator_snapshot(self):
        o,y,p=fixtures();y['as_of']='2026-01-02T22:00:00Z'
        y['records'][1]=dict(forecast_id='case-1',status='not_yet_mature',outcome=None)
        r=evaluate(o,y,p)
        self.assertEqual(r['outcome_status_counts']['not_yet_mature'],1)
        self.assertEqual(r['resolved_rows'],1)

    def test_future_evidence_or_freeze_rejected(self):
        o,y,p=fixtures();o['records'][0]['inputs'][0]['first_available_at']='2026-02-01T00:00:00Z'
        with self.assertRaises(ValueError):evaluate(o,y,p)
        o,y,p=fixtures();o['frozen_at']='2026-02-01T00:00:00Z'
        with self.assertRaises(ValueError):evaluate(o,y,p)

    def test_capture_bound_and_ingestion_delay_are_not_invented_first_publication(self):
        o,y,p=fixtures()
        evidence=o['records'][0]['inputs'][0]
        evidence.update(first_available_at=None,available_no_later_than='2026-01-01T19:59:45Z',
                        ingestion_delay_seconds=30,usable_from='2026-01-01T20:00:15Z',
                        availability_basis='invented capture-only bound')
        with self.assertRaises(ValueError):evaluate(o,y,p)
        evidence.update(ingestion_delay_seconds=10,usable_from='2026-01-01T19:59:55Z')
        self.assertTrue(evaluate(o,y,p)['coverage_gate_passed'])
        evidence['usable_from']='2026-01-01T19:59:40Z'
        with self.assertRaises(ValueError):evaluate(o,y,p)

    def test_invalid_probability_and_fallback_label(self):
        for value in (True, float('nan'),float('inf'),-1,2,None):
            o,y,p=fixtures();p[0]['probability']=value
            r=evaluate(o,y,p)
            self.assertEqual(r['invalid_resolved_predictions'],1)
            self.assertEqual(r['rows'][0]['system_with_fallback_loss'],.25)
            self.assertFalse(r['coverage_gate_passed'])

    def test_row_session_event_weights_distinct(self):
        o,y,p=fixtures(n=3)
        o['records'][1]['session_key']=o['records'][0]['session_key']
        o['records'][1]['event_id']=o['records'][0]['event_id']
        r=evaluate(o,y,p)
        self.assertAlmostEqual(r['row_weighted']['system_with_baseline_fallback_loss'],1/3)
        self.assertAlmostEqual(r['session_weighted']['system_with_baseline_fallback_loss'],.25)
        self.assertEqual(r['session_weighted'],r['event_weighted'])

    def test_duplicate_json_rejected(self):
        with self.assertRaises(ValueError):json.loads('{"probability":0,"probability":1}',object_pairs_hook=unique_object)

    def test_wrong_target_and_units_contract_rejected(self):
        o,y,p=fixtures();o['target_contract']['kind']='quantile'
        with self.assertRaises(ValueError):evaluate(o,y,p)
        o,y,p=fixtures();o['records'][1]['units']='percent'
        with self.assertRaises(ValueError):evaluate(o,y,p)
        o,y,p=fixtures();del o['target_contract']['units']
        with self.assertRaises(ValueError):evaluate(o,y,p)

    def test_target_bounds_and_quantile_omission(self):
        o,y,p=fixtures('quantile');y['records'][0]['outcome']=.2
        p[0]['quantiles']['0.1']=-1.01
        r=quantile_evaluate(o,y,p,(.1,.5,.9))
        self.assertEqual(r['invalid_reasons'],{'target_bounds_violation':1})
        r=quantile_evaluate(o,y,p[:1],(.1,.5,.9))
        self.assertEqual(r['resolved_rows'],2)
        self.assertEqual(r['missing_resolved_predictions'],1)
        y['records'][0]['outcome']=-1.1
        with self.assertRaises(ValueError):quantile_evaluate(o,y,p,(.1,.5,.9))

    def test_paired_comparison_and_reproducibility(self):
        o,y,p=fixtures(n=8)
        a=evaluate(o,y,[dict(forecast_id=x['forecast_id'],probability=.5) for x in p])
        b=evaluate(o,y,[dict(forecast_id=x['forecast_id'],probability=y['records'][i]['outcome']) for i,x in enumerate(p)])
        r=compare(a,b,2,.01,200)
        self.assertEqual(r['paired_mean_improvement'],.25)
        self.assertEqual(r['percentile_interval_95'],[.25,.25])
        self.assertEqual(r,compare(a,b,2,.01,200))
        altered=copy.deepcopy(b);altered['outcome_sha256']='different'
        with self.assertRaises(ValueError):compare(a,altered,2,.01,200)
        with self.assertRaises(ValueError):compare(a,b,5,.01,200)

    def test_binary_and_quantile_cli_read_separate_ledgers(self):
        root=Path(__file__).parent
        with tempfile.TemporaryDirectory() as directory:
            temporary=Path(directory)
            for kind,script in [('binary','forecast_metrics.py'),('quantile','continuous_forecast_metrics.py')]:
                o,y,p=fixtures(kind)
                for filename,content in [('opportunities.json',o),('outcomes.json',y)]:
                    (temporary/filename).write_text(json.dumps(content))
                (temporary/'predictions.jsonl').write_text(''.join(json.dumps(r)+'\n' for r in p))
                command=[sys.executable,str(root/script),'--opportunities',str(temporary/'opportunities.json'),
                         '--outcomes',str(temporary/'outcomes.json'),'--predictions',str(temporary/'predictions.jsonl')]
                if kind=='quantile':command+=['--levels','0.1,0.5,0.9']
                result=subprocess.run(command,capture_output=True,text=True,check=True)
                report=json.loads(result.stdout)
                self.assertEqual(report['resolved_rows'],2)
                self.assertTrue(report['coverage_gate_passed'])

    def test_sparse_monthly_decisions_do_not_require_twenty_observation_blocks(self):
        o,y,p=fixtures(n=6)
        o['target_contract']['horizon_sessions']=20
        o['target_contract']['calendar_id']='synthetic_weekdays_not_US_exchange'
        y['as_of']='2026-08-01T00:00:00Z'
        for i,row in enumerate(o['records']):
            decision=datetime(2026,i+1,1,20)
            while decision.weekday()>4:decision+=timedelta(days=1)
            target=decision
            for _ in range(20):
                target+=timedelta(days=1)
                while target.weekday()>4:target+=timedelta(days=1)
            row.update(session_key=decision.date().isoformat(),forecast_at=decision.isoformat()+'Z',
                       target_at=target.isoformat()+'Z',mature_at=(target+timedelta(hours=1)).isoformat()+'Z')
            y['records'][i]['resolved_at']=row['mature_at']
        a=evaluate(o,y,p);b=evaluate(o,y,p)
        r=compare(a,b,2,.01,100)
        self.assertLessEqual(r['max_observed_label_window_span_decision_sessions'],2)
        self.assertEqual(r['block_decision_sessions'],2)
        with self.assertRaises(ValueError):compare(a,b,1,.01,100)

    def test_paired_result_stays_provisional_until_registered_outcomes_mature(self):
        o,y,p=fixtures(n=8)
        y['as_of']='2026-01-08T22:00:00Z'
        y['records'][-1]=dict(forecast_id='case-7',status='not_yet_mature',outcome=None)
        a=evaluate(o,y,[dict(forecast_id=r['forecast_id'],probability=.5) for r in p])
        b=evaluate(o,y,[dict(forecast_id=r['forecast_id'],probability=y['records'][i]['outcome']
                            if y['records'][i]['outcome'] is not None else .5) for i,r in enumerate(p)])
        result=compare(a,b,2,.01,100)
        self.assertEqual(result['paired_mean_improvement'],.25)
        self.assertEqual(result['registered_immature_outcomes'],1)
        self.assertTrue(result['decision'].startswith('provisional_only'))


if __name__=='__main__':
    unittest.main()
