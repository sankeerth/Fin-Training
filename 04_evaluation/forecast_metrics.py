"""Binary forecast diagnostics. Input is an evaluation manifest, not a model prompt."""
import argparse
from collections import defaultdict
from datetime import datetime
import json
import math
from pathlib import Path


def probability(value):
    return type(value) in (int, float) and math.isfinite(value) and 0 <= value <= 1


def timestamp(value):
    parsed = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise ValueError('Timestamps must include an explicit timezone')
    return parsed


def mean(values):
    return sum(values) / len(values) if values else None


def event_mean(records, field):
    groups = defaultdict(list)
    for row in records:
        groups[row['event_id']].append(row[field])
    return mean([mean(values) for values in groups.values()])


def evaluate(rows):
    seen = set()
    scored, valid = [], []
    pending = 0
    for row in rows:
        identifier = row['forecast_id']
        if not isinstance(identifier, str) or identifier in seen:
            raise ValueError('forecast_id must be a unique string')
        seen.add(identifier)
        if not isinstance(row['event_id'], str) or not row['event_id']:
            raise ValueError('event_id must be a nonempty string')
        if timestamp(row['forecast_at']) >= timestamp(row['target_at']):
            raise ValueError(f'{identifier}: forecast must precede target')
        baseline = row['baseline_probability']
        if not probability(baseline):
            raise ValueError(f'{identifier}: invalid preregistered baseline probability')
        outcome = row.get('outcome')
        if outcome is None:
            pending += 1
            continue
        if type(outcome) is not int or outcome not in (0, 1):
            raise ValueError(f'{identifier}: binary outcome must be integer 0 or 1')
        prediction = row.get('probability')
        is_valid = probability(prediction)
        baseline_loss = (baseline - outcome) ** 2
        loss = (prediction - outcome) ** 2 if is_valid else baseline_loss
        result = {'forecast_id': identifier, 'event_id': row['event_id'],
                  'valid': is_valid, 'brier_with_baseline_fallback': loss,
                  'baseline_brier': baseline_loss}
        scored.append(result)
        if is_valid:
            # Declared clipping is only for finite log-loss reporting, not Brier.
            clipped = min(1 - 1e-15, max(1e-15, prediction))
            result['log_loss'] = -(outcome * math.log(clipped)
                                   + (1 - outcome) * math.log1p(-clipped))
            valid.append(result)
    fallback_brier = event_mean(scored, 'brier_with_baseline_fallback')
    baseline_brier = event_mean(scored, 'baseline_brier')
    return {
        'total_manifest_rows': len(rows), 'pending_outcomes': pending,
        'resolved_rows': len(scored), 'valid_resolved_forecasts': len(valid),
        'resolved_coverage': len(valid) / len(scored) if scored else None,
        'resolved_event_groups': len({row['event_id'] for row in scored}),
        'date_weighted_brier_valid_only': mean([x['brier_with_baseline_fallback'] for x in valid]),
        'date_weighted_baseline_brier_on_valid_only': mean([x['baseline_brier'] for x in valid]),
        'event_weighted_brier_with_baseline_fallback': fallback_brier,
        'event_weighted_baseline_brier': baseline_brier,
        'event_weighted_skill_with_baseline_fallback': (
            1 - fallback_brier / baseline_brier
            if baseline_brier is not None and baseline_brier > 0 else None),
        'date_weighted_log_loss_valid_only': mean([x['log_loss'] for x in valid]),
        'missing_forecast_policy': 'preregistered per-row baseline fallback; coverage reported separately',
        'log_loss_clip': 1e-15,
        'scope': 'binary development diagnostics; no dependence-aware confidence intervals or portfolio economics',
        'rows': scored,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', required=True, type=Path)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    rows = [json.loads(line) for line in args.input.read_text().splitlines() if line.strip()]
    serialized = json.dumps(evaluate(rows), indent=2, allow_nan=False)
    if args.output:
        args.output.write_text(serialized + '\n')
    else:
        print(serialized)


if __name__ == '__main__':
    main()
