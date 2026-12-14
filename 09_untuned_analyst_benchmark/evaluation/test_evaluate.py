"""Synthetic scorer/packaging controls; no market or model-performance evidence."""
import copy
import hashlib
import json
from pathlib import Path
import unittest
import subprocess
import sys
import tempfile
from evaluate import evaluate,parse_attempt,loads

ROOT=Path(__file__).resolve().parent.parent

class StarterControls(unittest.TestCase):
    def setUp(self):
        self.cases=json.loads((ROOT/'model_inputs/cases.json').read_text())
        self.labels=json.loads((ROOT/'evaluator_only/outcomes.template.json').read_text())
        self.output=dict(analysis_markdown='Synthetic arithmetic fixture, not an actual analysis',data_status='sufficient',time_integrity='unverified',reference=dict(session=self.cases[0]['reference_session'],close=100,price_basis='split_neutral_price_ex_dividends'),sources=[],calculations=[],conditions=[],forecasts=[dict(horizon_sessions=h,status='estimated',p_up=.75,q10=-.1,q50=.02,q90=.1) for h in (5,20,60)],limitations=['Synthetic fixture'])

    def attempt(self,index=0,output=None):
        p=copy.deepcopy(self.output if output is None else output)
        if isinstance(p,dict):p['reference']['session']=self.cases[index]['reference_session']
        return dict(case_id=self.cases[index]['case_id'],execution_status='completed',finish_reason='stop',raw_output=json.dumps(p))

    def resolve(self,index=0):
        o=self.labels[index];o.update(reference_close=100,source_manifest_id='synthetic-test-only',input_audit_status='unverifiable')
        # Date here tests identity handling, not a real exchange-calendar derivation.
        o['horizons'][1].update(status='resolved',expected_target_session='2027-01-04',target_session='2027-01-04',return_decimal=.04,label_qualified=True,label_source_ref='synthetic-test-only')

    def test_pending_labels_not_zero_and_missing_attempts_retained(self):
        r=evaluate(self.cases,[],self.labels)
        self.assertEqual((r['expected_cases'],r['received_attempts']),(15,0))
        h=r['forecast_metrics']['20'];self.assertEqual(h['resolved'],0)
        self.assertIsNone(h['model_plus_fixed_half_fallback_brier']);self.assertEqual(h['unresolved']['not_collected'],15)

    def test_known_losses_and_fallback_denominator(self):
        self.resolve(0);self.resolve(1)
        h=evaluate(self.cases,[self.attempt()],self.labels)['forecast_metrics']['20']
        self.assertEqual((h['resolved'],h['valid_forecasts'],h['fallback_count']),(2,1,1))
        self.assertAlmostEqual(h['standalone_valid_only_brier'],.0625)
        self.assertAlmostEqual(h['model_plus_fixed_half_fallback_brier'],.15625)
        self.assertAlmostEqual(h['median_mae_valid_only'],.02)
        self.assertAlmostEqual(h['mean_twice_pinball_valid_only'],(.028+.02+.012)/3)
        self.assertEqual(h['input_audited_forecasts'],0)

    def test_invalid_raw_generations_preserve_expected_cases(self):
        self.resolve()
        for raw in ('null','[]','"prose"','{"x":','```json\n{}\n```'):
            a=self.attempt();a['raw_output']=raw;r=evaluate(self.cases,[a],self.labels)
            self.assertEqual(r['expected_cases'],15);self.assertEqual(r['forecast_metrics']['20']['fallback_count'],1)
        a=self.attempt();a['finish_reason']='length'
        self.assertEqual(evaluate(self.cases,[a],self.labels)['forecast_metrics']['20']['valid_forecasts'],0)

    def test_forecast_type_domains_and_abstention(self):
        for field,value in [('p_up',True),('p_up',1.1),('q10',.3),('q90',float('inf'))]:
            p=copy.deepcopy(self.output);p['forecasts'][1][field]=value
            _,status=parse_attempt(self.attempt(output=p),self.cases[0]);self.assertIn('failure',status)
        p=copy.deepcopy(self.output)
        for f in p['forecasts']:f.update(status='not_estimated',p_up=None,q10=None,q50=None,q90=None)
        self.resolve();self.assertEqual(evaluate(self.cases,[self.attempt(output=p)],self.labels)['forecast_metrics']['20']['fallback_count'],1)

    def test_probability_median_inconsistency_flag_preserves_losses(self):
        self.resolve()
        for probability,median in ((.4,.02),(.6,-.02)):
            p=copy.deepcopy(self.output)
            p['forecasts'][1].update(p_up=probability,q50=median)
            r=evaluate(self.cases,[self.attempt(output=p)],self.labels)
            self.assertEqual(len(r['results'][0]['forecast_coherence_issues']),1)
            self.assertEqual(r['forecast_metrics']['20']['valid_forecasts'],1)
            self.assertAlmostEqual(r['forecast_metrics']['20']['standalone_valid_only_brier'],(probability-1)**2)
        for probability,median in ((.6,.02),(.4,-.02),(.5,.02),(.6,0)):
            p=copy.deepcopy(self.output)
            p['forecasts'][1].update(p_up=probability,q50=median)
            r=evaluate(self.cases,[self.attempt(output=p)],self.labels)
            self.assertEqual(r['results'][0]['forecast_coherence_issues'],[])

    def test_time_contamination_and_unknown_version(self):
        p=copy.deepcopy(self.output);p['sources']=[dict(source_id='fixture',url='https://example.test',published_at=None,version_available_at=self.cases[0]['cutoff_exclusive'],observation_end=None,timing_status='unknown',usage='fixture')]
        self.assertEqual(parse_attempt(self.attempt(output=p),self.cases[0])[1],'post_cutoff_source')
        p['sources'][0]['version_available_at']=None
        self.assertIsNotNone(parse_attempt(self.attempt(output=p),self.cases[0])[0])
        p['time_integrity']='contaminated'
        self.assertEqual(parse_attempt(self.attempt(output=p),self.cases[0])[1],'declared_time_contamination')

    def test_evaluator_owns_labels_and_ids(self):
        self.resolve();self.labels[0]['horizons'][1]['label_qualified']=False
        with self.assertRaises(ValueError):evaluate(self.cases,[self.attempt()],self.labels)
        a=self.attempt()
        with self.assertRaises(ValueError):evaluate(self.cases,[a,a],self.labels)
        with self.assertRaises(ValueError):evaluate(self.cases,[dict(case_id='unknown')],self.labels)
        with self.assertRaises(ValueError):loads('{"case_id":"a","case_id":"b"}')

    def test_calculation_future_inputs_rejected_without_losing_denominator(self):
        self.resolve()
        for ending in ('2026-01-05', '2026-01-04T00:00:00-05:00'):
            p=copy.deepcopy(self.output)
            p['calculations']=[dict(name='synthetic',formula='test',parameters={},input_source_ids=[],input_end=ending,value=1,status='computed')]
            report=evaluate(self.cases,[self.attempt(output=p)],self.labels)
            self.assertIn('calculation_input',report['results'][0]['response_status'])
            self.assertEqual(report['forecast_metrics']['20']['fallback_count'],1)
            self.assertEqual(report['forecast_metrics']['20']['resolved'],1)
        p['calculations'][0]['input_end']='2026-01-02'
        self.assertIsNotNone(parse_attempt(self.attempt(output=p),self.cases[0])[0])
        # Non-price information after Friday's close but before Sunday's cutoff is allowed.
        p['calculations'][0]['input_end']='2026-01-03'
        self.assertIsNotNone(parse_attempt(self.attempt(output=p),self.cases[0])[0])

    def test_malformed_nested_contracts_and_duplicate_sources_are_invalid(self):
        for field in ('conditions','calculations'):
            p=copy.deepcopy(self.output);p[field]=[None]
            self.assertIsNone(parse_attempt(self.attempt(output=p),self.cases[0])[0])
        p=copy.deepcopy(self.output)
        source=dict(source_id='one',url='https://example.invalid',published_at=None,version_available_at=None,observation_end=None,timing_status='unknown',usage='synthetic')
        p['sources']=[source,source]
        self.assertIsNone(parse_attempt(self.attempt(output=p),self.cases[0])[0])
        p['sources']=[source]
        p['calculations']=[dict(name='synthetic',formula='test',parameters={},input_source_ids=['not-listed'],input_end=None,value=None,status='unavailable')]
        self.assertIsNone(parse_attempt(self.attempt(output=p),self.cases[0])[0])

    def test_manifest_and_model_evaluator_boundary(self):
        manifest=json.loads((ROOT/'manifest.json').read_text())
        self.assertEqual(len(self.cases),15)
        for name,h in manifest['model_input_hashes'].items():self.assertEqual(hashlib.sha256((ROOT/name).read_bytes()).hexdigest(),h)
        for p in (ROOT/'model_inputs').rglob('*'):
            if p.is_file():
                self.assertNotIn('secondorderalpha.substack.com',p.read_text())
                self.assertNotIn('process_checks',p.read_text())
        registry=json.loads((ROOT/'evaluator_only/case_registry.json').read_text())['cases']
        self.assertEqual({c['case_id'] for c in self.cases},{c['case_id'] for c in registry})
        self.assertEqual(len({c['publication_group'] for c in registry}),9)
        self.assertEqual(len({c['instrument'] for c in registry}),10)

    def test_early_close_and_cutoff_offsets(self):
        panw=next(c for c in self.cases if c['instrument']=='PANW')
        self.assertIn('T13:00:00-05:00',panw['reference_regular_close_at'])
        self.assertTrue(self.cases[1]['cutoff_exclusive'].endswith('-04:00'))
        self.assertTrue(self.cases[-1]['cutoff_exclusive'].endswith('-05:00'))

    def test_recording_helper_and_cli_preserve_raw_failures(self):
        with tempfile.TemporaryDirectory() as directory:
            d=Path(directory);raw=d/'raw.txt';raw.write_text('not JSON; preserve exactly\n')
            predictions=d/'predictions.jsonl';labels=d/'outcomes.json';labels.write_text(json.dumps(self.labels))
            command=[sys.executable,str(ROOT/'evaluation/record_response.py'),'--case-id','B01','--raw',str(raw),'--status','completed','--finish','stop','--output',str(predictions)]
            subprocess.run(command,check=True,capture_output=True)
            self.assertNotEqual(subprocess.run(command,capture_output=True).returncode,0)
            result=subprocess.run([sys.executable,str(ROOT/'evaluation/evaluate.py'),'--predictions',str(predictions),'--outcomes',str(labels)],check=True,capture_output=True,text=True)
            report=json.loads(result.stdout)
            self.assertEqual((report['expected_cases'],report['received_attempts']),(15,1))
            self.assertIn('failure',report['results'][0]['response_status'])
            self.assertEqual(json.loads(predictions.read_text())['raw_output'],raw.read_text())

if __name__=='__main__':unittest.main()
