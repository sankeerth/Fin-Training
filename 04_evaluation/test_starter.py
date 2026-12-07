"""Development-fixture controls, including polarity and timestamp semantics."""
import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).parent
SPEC = importlib.util.spec_from_file_location('starter_score', ROOT/'starter/score.py')
SCORER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(SCORER)


class StarterControls(unittest.TestCase):
    def setUp(self):
        self.keys=SCORER.read_records(ROOT/'starter/fixtures/answer_keys.jsonl')
        self.responses={i:dict(case_id=i,answer={f:r['expected'] for f,r in k['checks'].items()})
                        for i,k in self.keys.items()}

    def test_all_known_answers_and_missing_denominator(self):
        report=SCORER.score(self.keys,self.responses)
        self.assertEqual(report['passed'],28)
        del self.responses['D021']
        self.assertEqual(SCORER.score(self.keys,self.responses)['passed'],27)
        self.assertEqual(SCORER.score(self.keys,self.responses)['cases'],28)

    def test_equivalent_timestamps_not_string_format(self):
        self.responses['D011']['answer']['release_time_utc']='2024-07-09T16:05:00-04:00'
        self.assertEqual(SCORER.score(self.keys,self.responses)['passed'],28)
        self.responses['D011']['answer']['release_time_utc']='2024-07-09T16:05:00'
        self.assertEqual(SCORER.score(self.keys,self.responses)['passed'],27)

    def test_polarity_is_reported_without_reweighting_cases(self):
        for row in self.responses.values():
            for f,v in row['answer'].items():
                if type(v) is bool:row['answer'][f]=False
        p=SCORER.score(self.keys,self.responses)['boolean_checks_by_expected_polarity']
        self.assertEqual(p['false']['accuracy'],1)
        self.assertEqual(p['true']['accuracy'],0)

    def test_unscored_explanation_cannot_be_claimed_as_reasoning_score(self):
        for row in self.responses.values():row['explanation']="I used next month's prices."
        report=SCORER.score(self.keys,self.responses)
        self.assertEqual(report['case_pass_rate'],1)
        self.assertIsNone(report['reasoning_score'])
        self.assertTrue(all(r['explanation_review']=='not_scored' for r in report['results']))

    def test_no_curator_verdicts_and_valid_family_ids(self):
        import csv
        with (ROOT/'evaluation_case_index.csv').open(newline='') as f:families={r['case_id'] for r in csv.DictReader(f)}
        for line in (ROOT/'starter/fixtures/prompts.jsonl').read_text().splitlines():
            row=json.loads(line)
            self.assertIn(row['case_family'],families)
            self.assertNotIn('"limitation":',row['prompt'])
            self.assertNotIn('"preserved_pre_release_version_established": false',row['prompt'])
            self.assertNotIn('"publication_clock_time_established": false',row['prompt'])


if __name__=='__main__':
    unittest.main()
