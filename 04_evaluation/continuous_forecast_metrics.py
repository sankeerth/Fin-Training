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


def average(values):
    return sum(values) / len(values) if values else None


def event_average(rows, getter):
    groups = defaultdict(list)
    for row in rows:
        groups[row['event_id']].append(getter(row))
    return average([average(group) for group in groups.values()])


def evaluate(rows, levels=DEFAULT_LEVELS):
    levels = levels_contract(levels)
    seen, strata = set(), set()
    scored, valid, reasons = [], [], defaultdict(int)
    pending = 0
    for row in rows:
        identifier = row['forecast_id']
        if not isinstance(identifier, str) or not identifier or identifier in seen:
            raise ValueError('forecast_id must be a nonempty unique string')
        seen.add(identifier)
        for field in ('event_id', 'target_definition_id', 'units'):
            if not isinstance(row[field], str) or not row[field]:
                raise ValueError(f'{identifier}: {field} must be nonempty')
        if type(row['nonnegative_target']) is not bool:
            raise ValueError('nonnegative_target must be a Boolean')
        strata.add((row['target_definition_id'], row['units'], row['nonnegative_target']))
        if len(strata) > 1:
            raise ValueError('Run each target definition/horizon/unit stratum separately')
        if timestamp(row['forecast_at']) >= timestamp(row['target_at']):
            raise ValueError(f'{identifier}: forecast must precede target')
        baseline, error = quantiles(row['baseline_quantiles'], levels, row['nonnegative_target'])
        if error:
            raise ValueError(f'{identifier}: invalid preregistered baseline: {error}')
        outcome = row.get('outcome')
        if outcome is None:
            pending += 1
            continue
        if not finite(outcome) or (row['nonnegative_target'] and outcome < 0):
            raise ValueError(f'{identifier}: invalid resolved outcome')
        prediction, error = quantiles(row.get('quantiles'), levels, row['nonnegative_target'])
        baseline_score = score_distribution(baseline, outcome, levels)
        result = {'forecast_id': identifier, 'event_id': row['event_id'],
                  'valid': error is None, 'invalid_reason': error,
                  'baseline': baseline_score,
                  'forecast_with_baseline_fallback': score_distribution(
                      prediction if prediction is not None else baseline, outcome, levels)}
        scored.append(result)
        if error is None:
            valid.append(result)
        else:
            reasons[error] += 1
    fallback = event_average(scored, lambda r: r['forecast_with_baseline_fallback']['wis'])
    baseline = event_average(scored, lambda r: r['baseline']['wis'])
    diagnostics = []
    for index, level in enumerate(levels):
        diagnostics.append({'level': level, 'event_weighted_fraction_y_le_quantile_valid_only':
                            event_average(valid, lambda r: r['forecast_with_baseline_fallback']['quantile_hits'][index])})
    intervals = []
    for index, level in enumerate(t for t in levels if t < 0.5):
        item = {'lower_level': level, 'nominal_coverage': 1 - 2 * level}
        for field in ('covered', 'width', 'underprediction_penalty', 'overprediction_penalty'):
            item['event_weighted_' + field + '_valid_only'] = event_average(
                valid, lambda r, i=index, f=field: r['forecast_with_baseline_fallback']['intervals'][i][f])
        intervals.append(item)
    return {'total_manifest_rows': len(rows), 'pending_outcomes': pending,
            'resolved_rows': len(scored), 'valid_resolved_forecasts': len(valid),
            'resolved_coverage': len(valid) / len(scored) if scored else None,
            'resolved_event_groups': len({r['event_id'] for r in scored}),
            'invalid_reasons': dict(reasons), 'quantile_levels': list(levels),
            'target_stratum': list(next(iter(strata))) if strata else None,
            'event_weighted_wis_valid_only': event_average(valid, lambda r: r['forecast_with_baseline_fallback']['wis']),
            'event_weighted_baseline_wis_on_valid_only': event_average(valid, lambda r: r['baseline']['wis']),
            'event_weighted_wis_with_baseline_fallback': fallback,
            'event_weighted_baseline_wis': baseline,
            'event_weighted_skill_with_baseline_fallback': (
                1 - fallback / baseline if baseline is not None and baseline > 0 else None),
            'quantile_diagnostics': diagnostics, 'interval_diagnostics': intervals,
            'missing_forecast_policy': 'preregistered baseline fallback; coverage reported separately',
            'wis_convention': 'median once; WIS equals twice mean pinball on the symmetric grid',
            'scope': 'development quantile diagnostics; no full-density CRPS, confidence intervals or trading economics',
            'rows': scored}


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f'Duplicate JSON key: {key}')
        result[key] = value
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', required=True, type=Path)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--levels', default=','.join(map(str, DEFAULT_LEVELS)))
    args = parser.parse_args()
    rows = [json.loads(line, object_pairs_hook=unique_object)
            for line in args.input.read_text().splitlines() if line.strip()]
    report = evaluate(rows, tuple(float(x) for x in args.levels.split(',')))
    serialized = json.dumps(report, indent=2, allow_nan=False)
    if args.output:
        args.output.write_text(serialized + '\n')
    else:
        print(serialized)


if __name__ == '__main__':
    main()
