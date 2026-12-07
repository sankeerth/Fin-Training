"""Evaluator-owned opportunity/outcome join. No market data or model calls."""
from collections import Counter
from datetime import date, datetime, timedelta
import hashlib
import json
import math
from pathlib import Path


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f'Duplicate JSON key: {key}')
        result[key] = value
    return result


def load_json(path):
    return json.loads(Path(path).read_text(), object_pairs_hook=unique_object)


def load_predictions(path):
    return [json.loads(line, object_pairs_hook=unique_object)
            for line in Path(path).read_text().splitlines() if line.strip()]


def timestamp(value):
    if not isinstance(value, str):
        raise ValueError('Timestamp must be a string')
    parsed = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise ValueError('Timestamp requires an explicit timezone')
    return parsed


def finite(value):
    return type(value) in (int, float) and math.isfinite(value)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':'),
                                    allow_nan=False).encode()).hexdigest()


def indexed(records, label):
    result = {}
    for row in records:
        identifier = row.get('forecast_id')
        if not isinstance(identifier, str) or not identifier or identifier in result:
            raise ValueError(f'{label}: forecast_id must be a nonempty unique string')
        result[identifier] = row
    return result


def validate_contract(contract, kind):
    for field in ('target_definition_id', 'units', 'price_basis', 'calendar_id'):
        if not isinstance(contract.get(field), str) or not contract[field]:
            raise ValueError(f'Target contract requires {field}')
    if contract.get('kind') != kind:
        raise ValueError('Wrong target kind for this scorer')
    if type(contract.get('horizon_sessions')) is not int or contract['horizon_sessions'] < 1:
        raise ValueError('Target requires a positive integer horizon_sessions')
    for field in ('lower_bound', 'upper_bound'):
        if field not in contract or (contract[field] is not None and not finite(contract[field])):
            raise ValueError(f'Target requires explicit finite-or-null {field}')
    lo, hi = contract['lower_bound'], contract['upper_bound']
    if lo is not None and hi is not None and lo > hi:
        raise ValueError('Inverted target bounds')
    if kind == 'binary' and (lo, hi) != (0, 1):
        raise ValueError('Binary target bounds must be 0 and 1')


def in_bounds(value, contract):
    return (finite(value)
            and (contract['lower_bound'] is None or value >= contract['lower_bound'])
            and (contract['upper_bound'] is None or value <= contract['upper_bound']))


def join(opportunities, outcomes, predictions, kind):
    """Only the evaluator supplies eligibility, timing, baseline and label status.

    Custodian labels/hashes document declared ownership; they cannot prove actual
    independence, provenance, complete input capture or absence of model memory.
    """
    if opportunities.get('schema_version') != '1.1' or outcomes.get('schema_version') != '1.1':
        raise ValueError('Ledger schema_version must be 1.1')
    ledger_id = opportunities.get('ledger_id')
    if not isinstance(ledger_id, str) or not ledger_id or outcomes.get('ledger_id') != ledger_id:
        raise ValueError('Opportunity and outcome ledger IDs must match')
    for obj in (opportunities, outcomes):
        if not isinstance(obj.get('custodian'), str) or not obj['custodian']:
            raise ValueError('Ledger requires a declared custodian')
    if opportunities['custodian'] == outcomes['custodian']:
        raise ValueError('Declare separate opportunity and outcome custody roles')
    contract = opportunities['target_contract']
    validate_contract(contract, kind)
    mode = opportunities.get('evaluation_mode')
    if mode not in ('retrospective_diagnostic', 'prospective'):
        raise ValueError('Declare retrospective_diagnostic or prospective mode')
    frozen = timestamp(opportunities['frozen_at'])
    as_of = timestamp(outcomes['as_of'])
    source = indexed(opportunities['records'], 'opportunities')
    labels = indexed(outcomes['records'], 'outcomes')
    submitted = indexed(predictions, 'predictions')
    if set(labels) != set(source):
        raise ValueError('Outcome ledger must account for every opportunity exactly once')
    if set(submitted) - set(source):
        raise ValueError('Unknown prediction IDs')
    allowed = {'forecast_id', 'probability' if kind == 'binary' else 'quantiles'}
    if any(set(row) - allowed for row in submitted.values()):
        raise ValueError('Predictions may not set outcomes, timing, eligibility or baseline fields')
    joined, statuses = [], Counter()
    for identifier, opportunity in source.items():
        opportunity_fields = {'forecast_id', 'event_id', 'instrument_id', 'session_key',
                              'forecast_at', 'target_at', 'mature_at', 'inputs',
                              'baseline_probability' if kind == 'binary' else 'baseline_quantiles'}
        if set(opportunity) != opportunity_fields:
            raise ValueError('Opportunity fields must match the single ledger-level target schema')
        decision = timestamp(opportunity['forecast_at'])
        target = timestamp(opportunity['target_at'])
        maturity = timestamp(opportunity['mature_at'])
        if not decision < target <= maturity:
            raise ValueError(f'{identifier}: require decision < target <= maturity')
        if mode == 'prospective' and frozen > decision:
            raise ValueError('Prospective opportunity ledger must be frozen before decisions')
        for field in ('event_id', 'instrument_id'):
            if not isinstance(opportunity.get(field), str) or not opportunity[field]:
                raise ValueError(f'Opportunity requires {field}')
        date.fromisoformat(opportunity['session_key'])
        inputs = opportunity.get('inputs')
        if not isinstance(inputs, list) or not inputs:
            raise ValueError('Declare at least one input provenance record')
        for evidence in inputs:
            bound = timestamp(evidence['available_no_later_than'])
            first = evidence['first_available_at']
            if first is not None and timestamp(first) > bound:
                raise ValueError('First-availability clock cannot exceed the established availability bound')
            delay = evidence['ingestion_delay_seconds']
            if type(delay) is not int or delay < 0:
                raise ValueError('Ingestion delay requires a nonnegative integer number of seconds')
            usable = timestamp(evidence['usable_from'])
            if usable != bound + timedelta(seconds=delay):
                raise ValueError('usable_from must equal the evidence bound plus declared ingestion delay')
            if usable > decision:
                raise ValueError(f'{identifier}: input postdates decision')
            if not evidence.get('input_id') or not evidence.get('availability_basis'):
                raise ValueError('Input requires ID and availability basis')
            sha = evidence.get('content_sha256', '')
            if len(sha) != 64 or any(c not in '0123456789abcdef' for c in sha):
                raise ValueError('Input requires lowercase SHA-256')
        label = labels[identifier]
        state = label.get('status')
        if state not in ('resolved', 'not_yet_mature', 'matured_unresolved', 'unresolvable'):
            raise ValueError('Unknown outcome status')
        if maturity > as_of and state != 'not_yet_mature':
            raise ValueError('Immature outcome cannot be treated as resolved/censored')
        if maturity <= as_of and state == 'not_yet_mature':
            raise ValueError('Matured outcome cannot be marked not_yet_mature')
        if state == 'resolved':
            resolved_at = timestamp(label['resolved_at'])
            if not maturity <= resolved_at <= as_of:
                raise ValueError('Resolution must follow maturity and precede outcome snapshot')
            y = label.get('outcome')
            if not in_bounds(y, contract) or (kind == 'binary' and (type(y) is not int or y not in (0, 1))):
                raise ValueError('Resolved outcome violates target contract')
        elif label.get('outcome') is not None:
            raise ValueError('Unresolved/censored outcome must be null')
        if state in ('matured_unresolved', 'unresolvable') and not label.get('reason'):
            raise ValueError('Unresolved/censored outcome requires a reason')
        statuses[state] += 1
        row = dict(opportunity)
        row.update(target_definition_id=contract['target_definition_id'], units=contract['units'],
                   outcome=label.get('outcome'), outcome_status=state,
                   prediction_present=identifier in submitted)
        row.update(submitted.get(identifier, {}))
        joined.append(row)
    return joined, {'ledger_id': ledger_id, 'opportunity_sha256': digest(opportunities),
                    'outcome_sha256': digest(outcomes), 'outcome_as_of': outcomes['as_of'],
                    'target_contract': contract, 'evaluation_mode': mode,
                    'total_opportunities': len(source), 'outcome_status_counts': dict(statuses),
                    'submitted_predictions': len(submitted),
                    'missing_prediction_ids': sorted(set(source) - set(submitted)),
                    'provenance_limit': 'Declared custody and input assertions require independent source audit'}


def grouped_mean(records, field, group):
    values = {}
    for row in records:
        values.setdefault(row[group], []).append(row[field])
    return sum(sum(v) / len(v) for v in values.values()) / len(values) if values else None


def report_scores(records, metadata, min_coverage=1.0):
    if not finite(min_coverage) or not 0 <= min_coverage <= 1:
        raise ValueError('min_coverage must lie in [0, 1] and be fixed before the run')
    valid = [r for r in records if r['valid']]
    coverage = len(valid) / len(records) if records else None
    result = dict(metadata, resolved_rows=len(records), valid_resolved_forecasts=len(valid),
                  resolved_coverage=coverage, minimum_coverage=min_coverage,
                  coverage_gate_passed=coverage is not None and coverage >= min_coverage,
                  missing_resolved_predictions=sum(not r['prediction_present'] for r in records),
                  invalid_resolved_predictions=sum(r['prediction_present'] and not r['valid'] for r in records),
                  invalid_reasons=dict(Counter(r['invalid_reason'] for r in records if not r['valid'])),
                  rows=records,
                  scope='development diagnostics; no model results, trading economics or automatic promotion')
    for group, name in ((None, 'row'), ('session_key', 'session'), ('event_id', 'event')):
        def avg(rs, field):
            if group:
                return grouped_mean(rs, field, group)
            return sum(r[field] for r in rs) / len(rs) if rs else None
        loss, baseline = avg(records, 'system_with_fallback_loss'), avg(records, 'baseline_loss')
        result[name + '_weighted'] = {
            'standalone_valid_only_loss': avg(valid, 'model_loss'),
            'matched_baseline_valid_only_loss': avg(valid, 'baseline_loss'),
            'system_with_baseline_fallback_loss': loss,
            'baseline_loss': baseline,
            'system_with_baseline_fallback_skill': 1 - loss / baseline if baseline is not None and baseline > 0 else None}
    return result
