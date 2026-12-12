"""Adversarial regressions for the independent review, not model evaluations."""
import copy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import subprocess
import sys
from input_contract import project_episode,project_elementary
from market_contract import validate_rows,expected_sessions
from execute_baseline import normalize,run
from score_diagnostic import evaluate,starter
from derive_episodes import condition_targets

ROOT=Path(__file__).resolve().parent

class ReviewRepairs(unittest.TestCase):
    def setUp(self):
        self.packets=json.loads((ROOT/'development_packets.json').read_text())
        self.inputs=[json.loads(x) for x in (ROOT/'diagnostic_inputs.jsonl').read_text().splitlines()]
        self.jobs=[json.loads(x) for x in (ROOT.parent/'data/baseline_requests.jsonl').read_text().splitlines()]

    def test_top_level_and_nested_canaries_rejected(self):
        for path in ('top','ohlc','tool_features','conditions','record'):
            p=copy.deepcopy(self.packets[0]);target=p if path=='top' else p['evidence_contract']['records'][0] if path=='record' else p[path]
            target['future_outcome']='FUTURE_CANARY'
            with self.assertRaises(ValueError):project_episode(p)
        x=copy.deepcopy(self.inputs[0]);x['inputs']['future_return']=999
        with self.assertRaises(ValueError):project_elementary(x)
        x=copy.deepcopy(self.inputs[-4]);x['inputs']['flow_evidence']['answer_key']=True
        with self.assertRaises(ValueError):project_elementary(x)

    def test_availability_and_observation_boundary(self):
        for field in ('availability_bound','observation_end'):
            p=copy.deepcopy(self.packets[0]);p['evidence_contract']['records'][0][field]='2027-01-01T00:00:00Z'
            with self.assertRaises(ValueError):project_episode(p)
        for p in self.packets:project_episode(p)
        # Later timestamps in hypothetical availability exercises are intentional,
        # visibly classified as non-forecast smoke tasks, not usable market evidence.
        self.assertIn('not_forecast',project_elementary(self.inputs[-1])['task_mode'])

    def test_r3_prior_evidence_and_missing_variant(self):
        p=self.packets[-1];visible=project_episode(p)
        self.assertEqual(visible['prior_thesis']['cancellation_close_below'],393.88)
        self.assertFalse(condition_targets(p)['inherited_cancellation_met']['expected'])
        q=copy.deepcopy(p);del q['prior_thesis'];project_episode(q)
        self.assertEqual(condition_targets(q)['inherited_cancellation_met']['expected'],'not_supplied')
        self.assertEqual(condition_targets(self.packets[1])['conservative_rule_status']['expected'],'not_uniquely_specified')

    def test_registered_calendar_rejects_same_missing_day_and_extra_session(self):
        expected=expected_sessions()
        for name in ('smh_price_sample.json','spy_transfer_sample.json'):
            rows=json.loads((ROOT/name).read_text())['rows'];validate_rows(rows,expected_sessions=expected)
            bad=rows[:230]+rows[231:]
            with self.assertRaises(ValueError):validate_rows(bad,expected_sessions=expected)
            bad=copy.deepcopy(rows);bad.insert(1,dict(bad[0],date='2025-01-04'))
            with self.assertRaises(ValueError):validate_rows(bad,expected_sessions=expected)

    def test_strict_volume_and_empty_short_inputs(self):
        row=json.loads((ROOT/'smh_price_sample.json').read_text())['rows'][0]
        for v in (-0.5,1.5,True,'1.0','-1','01',None):
            with self.assertRaises(ValueError):validate_rows([dict(row,volume=v)])
        for rows in ([],[row]):
            with self.assertRaises(ValueError):validate_rows(rows,minimum=201)

    def test_mixed_generations_keep_full_denominator(self):
        field_jobs=[x for x in self.jobs if x['task_group']=='paired_fields']
        raw=['null','[]','"prose"','```json\n{}\n```','{"answer":','{"answer":null,"explanation":"x"}']
        attempts=[dict(case_id=j['case_id'],raw_output=text,finish_reason='stop') for j,text in zip(field_jobs,raw)]
        attempts.append(dict(case_id=field_jobs[6]['case_id'],execution_status='timeout'))
        attempts.append(dict(case_id=field_jobs[7]['case_id'],raw_output='{}',finish_reason='length'))
        key=starter.read_records(ROOT/'diagnostic_keys.jsonl')
        j=field_jobs[8];answer={f:r['expected'] for f,r in key[j['case_id']]['checks'].items()}
        attempts.append(dict(case_id=j['case_id'],raw_output=json.dumps(dict(answer=answer,explanation='fixture')),finish_reason='stop'))
        audit,fields,briefs=normalize(self.jobs,attempts)
        report=evaluate(key,{x['case_id']:x for x in fields})
        self.assertEqual((len(audit),len(fields),len(briefs)),(17,14,3))
        self.assertEqual((report['cases'],report['paired_diagnostics']['pairs'],report['passed']),(14,7,1))
        self.assertEqual(report['paired_diagnostics']['joint_passes'],0)
        self.assertTrue(any(x['status']=='timeout' for x in audit))
        self.assertTrue(all(x['raw_output_sha256'] for x in audit if type(x['raw_output']) is str))

    def test_duplicate_unknown_and_retry_rejected(self):
        a=dict(case_id=self.jobs[0]['case_id'],execution_status='timeout')
        for attempts in ([a,a],[dict(case_id='unknown')]):
            with self.assertRaises(ValueError):normalize(self.jobs,attempts)

    def test_malformed_direct_score_does_not_crash(self):
        keys=starter.read_records(ROOT/'diagnostic_keys.jsonl');identifier=next(iter(keys))
        for value in (None,[],'invalid',{'answer':None}):
            report=evaluate(keys,{identifier:value})
            self.assertEqual(report['passed'],0);self.assertEqual(report['cases'],14)

    def test_adapter_errors_and_timeouts_are_retained(self):
        with patch('execute_baseline.subprocess.run',side_effect=subprocess.TimeoutExpired(['adapter'],1,output=b'partial')):
            result=run(self.jobs[:1],['adapter'],1)
        self.assertEqual(result[0]['execution_status'],'timeout')
        self.assertEqual(result[0]['adapter_stdout'],'partial')
        with patch('execute_baseline.subprocess.run',side_effect=FileNotFoundError('missing')):
            self.assertEqual(run(self.jobs[:1],['adapter'],1)[0]['execution_status'],'adapter_unavailable')

    def test_episode_derivations_are_current(self):
        from derive_episodes import build
        build(check_only=True)

    def test_integration_tool_and_cross_route_split_guards(self):
        from analyst_tools import call
        from validate_splits import validate
        data=json.loads((ROOT.parent/'data/integration_diagnostic.json').read_text())
        self.assertEqual(len(data['cases']),8)
        for case in data['cases']:
            if case['tool_contract']:
                tool=case['tool_contract'];actual=call(dict(tool=tool['name'],arguments=tool['required_arguments']))
                for k,v in tool['expected_result'].items():self.assertEqual(actual[k],v)
        registry=json.loads((ROOT.parent/'data/split_registry.json').read_text())
        self.assertEqual(validate(registry)['protected'],0)
        with self.assertRaises(ValueError):validate(registry,training_ids=['SOA-R1'])
        bad=copy.deepcopy(registry);bad['records'][0]['partition']='training'
        with self.assertRaises(ValueError):validate(bad)
        with self.assertRaises(ValueError):call(dict(tool='cash_settled_put_spread_expiry',arguments=dict(long_put=100,short_put=90,debit=True,multiplier=100,settlement=95)))

    def test_offline_executor_cli_and_scoring_end_to_end(self):
        with tempfile.TemporaryDirectory() as directory:
            folder=Path(directory);attempts=folder/'attempts.jsonl'
            attempts.write_text(json.dumps(dict(case_id=self.jobs[0]['case_id'],raw_output='null',finish_reason='stop'))+'\n')
            output=folder/'run'
            subprocess.run([sys.executable,str(ROOT/'execute_baseline.py'),'--attempts',str(attempts),'--output',str(output)],check=True,capture_output=True,text=True)
            result=subprocess.run([sys.executable,str(ROOT/'score_diagnostic.py'),'--responses',str(output/'field_responses.jsonl')],check=True,capture_output=True,text=True)
            report=json.loads(result.stdout)
            self.assertEqual((report['cases'],report['paired_diagnostics']['pairs'],report['passed']),(14,7,0))
            self.assertEqual(len((output/'audit.jsonl').read_text().splitlines()),17)
            self.assertEqual(json.loads((output/'run_manifest.json').read_text())['mode'],'offline_normalization')

if __name__=='__main__':unittest.main()
