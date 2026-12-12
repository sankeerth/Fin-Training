import unittest
from score_diagnostic import evaluate, starter, ROOT


class PairedDiagnosticControls(unittest.TestCase):
    def setUp(self):
        self.keys = starter.read_records(ROOT/'diagnostic_keys.jsonl')
        self.exact = {identifier: {'answer': {field: rule['expected'] for field, rule in key['checks'].items()}}
                      for identifier, key in self.keys.items()}

    def test_correct_pairs_and_omission_denominator(self):
        self.assertEqual(evaluate(self.keys, self.exact)['paired_diagnostics']['joint_passes'], 7)
        del self.exact['SOA-D01-A']
        report = evaluate(self.keys, self.exact)['paired_diagnostics']
        self.assertEqual(report['pairs'], 7)
        self.assertEqual(report['joint_passes'], 6)

    def test_degenerate_answers_cannot_pass_a_pair(self):
        for truth in (True, False):
            responses = {identifier: {'answer': {field: truth if type(rule['expected']) is bool else 0
                                                 for field, rule in key['checks'].items()}}
                         for identifier, key in self.keys.items()}
            self.assertEqual(evaluate(self.keys, responses)['paired_diagnostics']['joint_passes'], 0)
        self.assertEqual(evaluate(self.keys, {})['paired_diagnostics']['pairs'], 7)


if __name__ == '__main__':
    unittest.main()
