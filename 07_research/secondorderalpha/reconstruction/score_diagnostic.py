"""Pair-level public diagnostic report using the existing structured scorer.

Does not evaluate explanations, source fidelity or predictive performance.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
loader = importlib.util.spec_from_file_location('starter_score', ROOT.parents[2]/'04_evaluation/starter/score.py')
starter = importlib.util.module_from_spec(loader)
loader.loader.exec_module(starter)


def evaluate(keys, responses):
    report = starter.score(keys, responses)
    by_id = {r['case_id']: r for r in report['results']}
    families = {}
    for identifier, key in keys.items():
        families.setdefault(key['family'], []).append(identifier)
    pairs = []
    for family, identifiers in sorted(families.items()):
        if len(identifiers) != 2:
            raise ValueError('Every paired diagnostic family must have exactly two cases')
        a, b = identifiers
        changed = [field for field in keys[a]['checks']
                   if field in keys[b]['checks']
                   and keys[a]['checks'][field]['expected'] != keys[b]['checks'][field]['expected']]
        if not changed:
            raise ValueError('Pair needs a discriminative target field')
        flips = {field: bool(by_id[a]['field_results'][field] and by_id[b]['field_results'][field])
                 for field in changed}
        pairs.append(dict(family=family, case_ids=identifiers,
                          both_responses_present=all(x in responses for x in identifiers),
                          joint_case_pass=all(by_id[x]['passed'] for x in identifiers),
                          discriminative_fields_correct_on_both=flips))
    report['paired_diagnostics'] = dict(pairs=len(pairs),
        joint_passes=sum(p['joint_case_pass'] for p in pairs),
        joint_pass_rate=sum(p['joint_case_pass'] for p in pairs)/len(pairs) if pairs else None,
        results=pairs,
        limitation='Correct response contrast under supplied contracts; not reasoning or forecast quality')
    dependencies=[ROOT/'diagnostic_keys.jsonl',ROOT/'diagnostic_inputs.jsonl',ROOT/'score_diagnostic.py',ROOT/'build_diagnostic.py',ROOT.parents[2]/'04_evaluation/starter/score.py']
    report['scoring_hashes']={str(p.relative_to(ROOT.parents[2])):hashlib.sha256(p.read_bytes()).hexdigest() for p in dependencies}
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--responses', required=True, type=Path)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    report = evaluate(starter.read_records(ROOT/'diagnostic_keys.jsonl'), starter.read_records(args.responses))
    report['response_file_sha256']=hashlib.sha256(args.responses.read_bytes()).hexdigest()
    text = json.dumps(report, indent=2, allow_nan=False)+'\n'
    if args.output:
        args.output.write_text(text)
    else:
        print(text)
