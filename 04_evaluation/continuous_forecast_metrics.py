"""Single-target-stratum quantile diagnostics; not a backtest or density estimator."""
import argparse
from collections import defaultdict
from datetime import datetime
import json
import math
from pathlib import Path

DEFAULT_LEVELS = (0.05, 0.10, 0.25, 0.50, 0.75, 0.90, 0.95)


def finite(value):
    return type(value) in (int, float) and math.isfinite(value)


def timestamp(value):
    parsed = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise ValueError('Timestamps require an explicit timezone')
    return parsed


def levels_contract(levels):
    levels = tuple(levels)
    if (not levels or any(not finite(x) or not 0 < x < 1 for x in levels)
            or list(levels) != sorted(set(levels)) or 0.5 not in levels):
        raise ValueError('Levels must be unique increasing probabilities including 0.5')
    lower = [x for x in levels if x < 0.5]
    if len(levels) != 2 * len(lower) + 1 or any(
            not math.isclose(a + b, 1.0, abs_tol=1e-12, rel_tol=0)
            for a, b in zip(lower, reversed([x for x in levels if x > 0.5]))):
        raise ValueError('WIS requires a symmetric central-interval grid')
    return levels


def quantiles(value, levels, nonnegative):
    if not isinstance(value, dict):
        return None, 'missing_or_nonmapping'
    parsed = {}
    for key, number in value.items():
        if not isinstance(key, str):
            return None, 'invalid_level'
        try:
            level = float(key)
        except ValueError:
            return None, 'invalid_level'
        if not math.isfinite(level) or level in parsed:
            return None, 'duplicate_or_invalid_level'
        if not finite(number):
            return None, 'nonfinite_or_nonnumeric_quantile'
        parsed[level] = number
    if set(parsed) != set(levels):
        return None, 'missing_or_unexpected_level'
    values = [parsed[x] for x in levels]
    if nonnegative and any(x < 0 for x in values):
        return None, 'negative_nonnegative_target'
    if any(a > b for a, b in zip(values, values[1:])):
        return None, 'crossing_quantiles'
    return parsed, None


def score_distribution(prediction, outcome, levels):
    losses = [max(t * (outcome - prediction[t]),
                  (t - 1) * (outcome - prediction[t])) for t in levels]
    total = 0.5 * abs(outcome - prediction[0.5])
    intervals = []
    lower = [t for t in levels if t < 0.5]
    upper = list(reversed([t for t in levels if t > 0.5]))
    for t, high in zip(lower, upper):
        alpha = 2 * t
        lo, hi = prediction[t], prediction[high]
        under = 2 / alpha * max(outcome - hi, 0)
        over = 2 / alpha * max(lo - outcome, 0)
        width = hi - lo
        interval_score = width + under + over
        total += alpha / 2 * interval_score
        intervals.append({'lower_level': t, 'upper_level': high,
                          'nominal_coverage': 1 - alpha,
                          'covered': int(lo <= outcome <= hi), 'width': width,
                          'underprediction_penalty': under,
                          'overprediction_penalty': over,
                          'interval_score': interval_score})
    return {'wis': total / (len(lower) + 0.5),
            'mean_pinball': sum(losses) / len(losses),
            'quantile_hits': [int(outcome <= prediction[t]) for t in levels],
            'intervals': intervals}


def evaluate(opportunities, outcomes, predictions, levels=DEFAULT_LEVELS, min_coverage=1.0):
    from forecast_ledger import join, in_bounds, report_scores
    levels = levels_contract(levels)
    rows, metadata = join(opportunities, outcomes, predictions, 'quantile')
    contract = metadata['target_contract']
    scored = []
    for row in rows:
        baseline, error = quantiles(row['baseline_quantiles'], levels, False)
        if error or any(not in_bounds(v, contract) for v in (baseline or {}).values()):
            raise ValueError('Baseline quantiles violate levels or target bounds')
        if row['outcome_status'] != 'resolved':
            continue
        prediction, error = quantiles(row.get('quantiles'), levels, False)
        if not error and any(not in_bounds(v, contract) for v in prediction.values()):
            error = 'target_bounds_violation'
        if not row['prediction_present']:
            error = 'missing_prediction'
        y = row['outcome']
        base_score = score_distribution(baseline, y, levels)
        model_score = score_distribution(prediction, y, levels) if error is None else None
        item = {k: row[k] for k in ('forecast_id', 'event_id', 'session_key', 'forecast_at', 'target_at', 'prediction_present')}
        item.update(valid=error is None, invalid_reason=error,
                    baseline_loss=base_score['wis'], model_loss=model_score['wis'] if model_score else None,
                    system_with_fallback_loss=model_score['wis'] if model_score else base_score['wis'],
                    baseline_distribution_score=base_score, model_distribution_score=model_score)
        scored.append(item)
    report = report_scores(scored, metadata, min_coverage)
    report.update(metric='wis', quantile_levels=list(levels),
                  wis_convention='median once; WIS equals twice mean pinball on symmetric grid')
    valid = [r for r in scored if r['valid']]
    from forecast_ledger import grouped_mean
    diagnostics = []
    for i, t in enumerate(levels):
        hits = [dict(r, hit=r['model_distribution_score']['quantile_hits'][i]) for r in valid]
        diagnostics.append({'level': t, 'session_weighted_fraction_y_le_quantile_valid_only':
                            grouped_mean(hits, 'hit', 'session_key')})
    report['quantile_diagnostics'] = diagnostics
    intervals = []
    for i, t in enumerate(level for level in levels if level < .5):
        item = {'lower_level': t, 'nominal_coverage': 1-2*t}
        for field in ('covered', 'width', 'underprediction_penalty', 'overprediction_penalty'):
            selected = [dict(r, value=r['model_distribution_score']['intervals'][i][field]) for r in valid]
            item['session_weighted_'+field+'_valid_only'] = grouped_mean(selected, 'value', 'session_key')
        intervals.append(item)
    report['interval_diagnostics'] = intervals
    return report


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f'Duplicate JSON key: {key}')
        result[key] = value
    return result


def main():
    from forecast_ledger import load_json, load_predictions
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--opportunities', required=True, type=Path)
    parser.add_argument('--outcomes', required=True, type=Path)
    parser.add_argument('--predictions', required=True, type=Path)
    parser.add_argument('--minimum-coverage', type=float, default=1.0)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--levels', default=','.join(map(str, DEFAULT_LEVELS)))
    args = parser.parse_args()
    report = evaluate(load_json(args.opportunities), load_json(args.outcomes),
                      load_predictions(args.predictions), tuple(float(x) for x in args.levels.split(',')),
                      args.minimum_coverage)
    serialized = json.dumps(report, indent=2, allow_nan=False)
    if args.output:
        args.output.write_text(serialized+'\n')
    else:
        print(serialized)


if __name__ == '__main__':
    main()
