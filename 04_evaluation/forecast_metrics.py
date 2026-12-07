"""Binary proper-score diagnostics using independently owned ledgers (schema 1.1)."""
import argparse
import json
import math
from pathlib import Path
from forecast_ledger import (finite, join, load_json, load_predictions, report_scores)


def probability(value):
    return finite(value) and 0 <= value <= 1


def evaluate(opportunities, outcomes, predictions, min_coverage=1.0):
    rows, metadata = join(opportunities, outcomes, predictions, 'binary')
    scored = []
    for row in rows:
        baseline = row['baseline_probability']
        if not probability(baseline):
            raise ValueError('Invalid evaluator-owned baseline probability')
        if row['outcome_status'] != 'resolved':
            continue
        y, p = row['outcome'], row.get('probability')
        valid = probability(p)
        base_loss = (baseline - y) ** 2
        item = {k: row[k] for k in ('forecast_id', 'event_id', 'session_key', 'forecast_at', 'target_at', 'prediction_present')}
        item.update(valid=valid, invalid_reason=None if valid else
                    ('missing_prediction' if not row['prediction_present'] else 'invalid_probability'),
                    baseline_loss=base_loss, model_loss=(p-y)**2 if valid else None,
                    system_with_fallback_loss=(p-y)**2 if valid else base_loss)
        if valid:
            clipped = min(1-1e-15, max(1e-15, p))
            item['log_loss'] = -(y*math.log(clipped)+(1-y)*math.log1p(-clipped))
        scored.append(item)
    report = report_scores(scored, metadata, min_coverage)
    valid = [r for r in scored if r['valid']]
    report.update(metric='brier', log_loss_clip=1e-15,
                  row_weighted_log_loss_valid_only=sum(r['log_loss'] for r in valid)/len(valid) if valid else None)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--opportunities', required=True, type=Path)
    parser.add_argument('--outcomes', required=True, type=Path)
    parser.add_argument('--predictions', required=True, type=Path)
    parser.add_argument('--minimum-coverage', type=float, default=1.0)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    report = evaluate(load_json(args.opportunities), load_json(args.outcomes),
                      load_predictions(args.predictions), args.minimum_coverage)
    serialized = json.dumps(report, indent=2, allow_nan=False)
    if args.output:
        args.output.write_text(serialized+'\n')
    else:
        print(serialized)


if __name__ == '__main__':
    main()
