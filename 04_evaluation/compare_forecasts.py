"""Paired session-loss comparison with a declared moving-block bootstrap."""
import argparse
import json
import math
import random
from pathlib import Path
from forecast_ledger import load_json


def percentile(values, fraction):
    values = sorted(values)
    position = (len(values)-1)*fraction
    i = int(position)
    return values[i] + (values[min(i+1, len(values)-1)]-values[i])*(position-i)


def compare(reference, candidate, block_sessions, minimum_effect, repetitions=2000, seed=20261206):
    for field in ('opportunity_sha256', 'outcome_sha256', 'target_contract', 'metric', 'minimum_coverage'):
        if reference[field] != candidate[field]:
            raise ValueError(f'Comparison mismatch: {field}')
    if reference.get('quantile_levels') != candidate.get('quantile_levels'):
        raise ValueError('Comparison requires identical quantile grids')
    if type(block_sessions) is not int or block_sessions < reference['target_contract']['horizon_sessions']:
        raise ValueError('Block length must be an integer at least the registered horizon; longer dependence may require more')
    if type(repetitions) is not int or repetitions < 100:
        raise ValueError('Use at least 100 resamples')
    if type(minimum_effect) not in (int, float) or not math.isfinite(minimum_effect) or minimum_effect <= 0:
        raise ValueError('Declare a positive minimum worthwhile loss reduction before test')
    a = {r['forecast_id']: r for r in reference['rows']}
    b = {r['forecast_id']: r for r in candidate['rows']}
    if set(a) != set(b):
        raise ValueError('Comparison must include identical resolved IDs')
    sessions = {}
    for key in a:
        if a[key]['session_key'] != b[key]['session_key'] or a[key]['event_id'] != b[key]['event_id']:
            raise ValueError('Comparison grouping mismatch')
        sessions.setdefault(a[key]['session_key'], []).append(
            a[key]['system_with_fallback_loss']-b[key]['system_with_fallback_loss'])
    differences = [sum(sessions[s])/len(sessions[s]) for s in sorted(sessions)]
    n = len(differences)
    if n < 2*block_sessions:
        raise ValueError('Too few resolved decision sessions for even two blocks; comparison is inconclusive')
    rng = random.Random(seed)
    draws = []
    for _ in range(repetitions):
        sampled = []
        while len(sampled) < n:
            start = rng.randrange(n-block_sessions+1)
            sampled.extend(differences[start:start+block_sessions])
        draws.append(sum(sampled[:n])/n)
    interval = [percentile(draws, .025), percentile(draws, .975)]
    gates = reference['coverage_gate_passed'] and candidate['coverage_gate_passed']
    unresolved = sum(reference['outcome_status_counts'].get(s, 0)
                     for s in ('matured_unresolved', 'unresolvable'))
    if not gates or unresolved:
        decision = 'not_eligible: coverage gate failed or mature outcomes unresolved/censored'
    elif interval[0] > minimum_effect:
        decision = 'evidence_of_minimum_effect_under_declared_design'
    else:
        decision = 'inconclusive_or_below_minimum_effect'
    return {'estimand': 'session-weighted reference minus candidate proper loss; baseline fallback system',
            'paired_mean_improvement': sum(differences)/n, 'percentile_interval_95': interval,
            'minimum_worthwhile_effect': minimum_effect, 'decision': decision,
            'resolved_sessions': n, 'block_sessions': block_sessions,
            'repetitions': repetitions, 'seed': seed,
            'opportunity_sha256': reference['opportunity_sha256'],
            'outcome_sha256': reference['outcome_sha256'],
            'limitations': 'Exploratory moving-block percentile interval, not proof of stationary dependence, causal value or trading edge. Blocks index ordered resolved decision sessions, not elapsed calendar days. Predeclare missing-session rules, examine longer blocks and regimes on development data; sparse sessions and few effective blocks weaken inference. Repeated model selection is not corrected.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reference', required=True, type=Path)
    parser.add_argument('--candidate', required=True, type=Path)
    parser.add_argument('--block-sessions', required=True, type=int)
    parser.add_argument('--minimum-effect', required=True, type=float)
    parser.add_argument('--repetitions', type=int, default=2000)
    parser.add_argument('--seed', type=int, default=20261206)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = compare(load_json(args.reference), load_json(args.candidate), args.block_sessions,
                     args.minimum_effect, args.repetitions, args.seed)
    body = json.dumps(result, indent=2, allow_nan=False)+'\n'
    if args.output:
        args.output.write_text(body)
    else:
        print(body, end='')


if __name__ == '__main__':
    main()
