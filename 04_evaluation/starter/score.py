"""Score structured development answers; no model calls or external dependencies."""
import argparse
import json
import math
from datetime import datetime
from pathlib import Path


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f'Duplicate JSON field: {key}')
        result[key] = value
    return result


def read_records(path):
    records = {}
    for line_number, line in enumerate(Path(path).read_text().splitlines(), 1):
        if not line.strip():
            continue
        row = json.loads(line, object_pairs_hook=unique_object)
        if type(row) is not dict or 'case_id' not in row:
            raise ValueError(f'{path}:{line_number}: expected object with case_id')
        case_id = row['case_id']
        if not isinstance(case_id, str) or not case_id or case_id in records:
            raise ValueError(f'{path}:{line_number}: invalid or duplicate case_id')
        records[case_id] = row
    return records


def matches(actual, rule):
    expected = rule['expected']
    if rule.get('comparison') == 'timestamp':
        try:
            def parsed(value):
                result = datetime.fromisoformat(value.replace('Z', '+00:00'))
                if result.tzinfo is None or result.utcoffset() is None:
                    raise ValueError('Explicit timezone required')
                return result
            return isinstance(actual, str) and parsed(actual) == parsed(expected)
        except (ValueError, TypeError, AttributeError):
            return False
    if type(expected) in (int, float):
        return (type(actual) in (int, float) and math.isfinite(actual)
                and abs(actual - expected) <= rule['absolute_tolerance'])
    return type(actual) is type(expected) and actual == expected


def score(keys, responses):
    unknown = set(responses) - set(keys)
    if unknown:
        raise ValueError(f'Unknown response IDs: {sorted(unknown)}')
    results = []
    for case_id, key in keys.items():
        if not key['checks']:
            raise ValueError(f'{case_id}: answer key contains no checks')
        response = responses.get(case_id, {})
        answer = response.get('answer', {}) if isinstance(response, dict) else {}
        if not isinstance(answer, dict):
            answer = {}
        fields = {field: field in answer and matches(answer[field], rule)
                  for field, rule in key['checks'].items()}
        results.append({'case_id': case_id, 'response_present': case_id in responses,
                        'passed': all(fields.values()), 'field_results': fields,
                        'explanation_review': 'not_scored'})
    passed = sum(row['passed'] for row in results)
    polarity = {}
    for expected in (False, True):
        checks = [(responses[case_id].get('answer', {}) if isinstance(responses.get(case_id), dict) else {}, field, rule)
                  for case_id, key in keys.items() for field, rule in key['checks'].items()
                  if type(rule['expected']) is bool and rule['expected'] is expected]
        successes = sum(isinstance(answer, dict) and field in answer and matches(answer[field], rule)
                        for answer, field, rule in checks)
        polarity[str(expected).lower()] = {'checks': len(checks), 'passed': successes,
                                         'accuracy': successes/len(checks) if checks else None}
    return {'cases': len(results), 'responses': len(responses), 'passed': passed,
            'case_pass_rate': passed / len(results) if results else None,
            'boolean_checks_by_expected_polarity': polarity,
            'reasoning_score': None,
            'scope': 'structured development checks only; no trading performance claim',
            'results': results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--responses', required=True, type=Path)
    parser.add_argument('--keys', type=Path,
                        default=Path(__file__).parent / 'fixtures/answer_keys.jsonl')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    report = score(read_records(args.keys), read_records(args.responses))
    serialized = json.dumps(report, indent=2, allow_nan=False)
    if args.output:
        args.output.write_text(serialized + '\n')
    else:
        print(serialized)


if __name__ == '__main__':
    main()
