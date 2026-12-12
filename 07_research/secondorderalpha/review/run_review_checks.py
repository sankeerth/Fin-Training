"""Bounded independent review checks; no network, installations or model calls.

Run from any directory. Mutations and rebuilds occur in a temporary checkout.
Only this directory's audit_results.json and file_inventory.csv are written.
Findings describe the inspected implementation; they are not model scores.
"""
import copy
import csv
from datetime import date, timedelta, datetime, timezone
from decimal import Decimal, localcontext
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
MODULE = HERE.parent
RECON = MODULE / 'reconstruction'
PROJECT = MODULE.parents[1]
sys.path.insert(0, str(RECON))
import reconstruct
import causal_replay
import score_diagnostic


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def unique(pairs):
    result = {}
    for k, v in pairs:
        if k in result:
            raise ValueError('Duplicate key: ' + k)
        result[k] = v
    return result


def read(path):
    def bad(x):
        raise ValueError('Nonfinite JSON: ' + x)
    return json.loads(path.read_text(), object_pairs_hook=unique, parse_constant=bad)


def execute(root, *args):
    p = subprocess.run([sys.executable, *args], cwd=root, text=True,
                       capture_output=True, timeout=45)
    if p.returncode:
        raise RuntimeError(p.stderr + p.stdout)
    return p.stdout + p.stderr


def decimal_rsi(values, n, mode):
    """Independent Decimal implementation of the documented mean-seeded contract."""
    if len(values) <= n:
        return None
    changes = [Decimal(str(values[i])) - Decimal(str(values[i-1]))
               for i in range(1, len(values))]
    gain = [max(Decimal(0), x) for x in changes]
    loss = [max(Decimal(0), -x) for x in changes]
    if mode == 'cutler':
        up, down = sum(gain[-n:]), sum(loss[-n:])
    else:
        up, down = sum(gain[:n]) / n, sum(loss[:n]) / n
        for i in range(n, len(changes)):
            up = (up * (n-1) + gain[i]) / n
            down = (down * (n-1) + loss[i]) / n
    return None if up + down == 0 else float(Decimal(100) * up / (up + down))


def main():
    result = {'scope': 'Independent local engineering audit; no model/edge result',
              'review_date_local': '2026-12-12',
              'run_at_utc': datetime.now(timezone.utc).isoformat(),
              'checkout_commit': subprocess.check_output(
                  ['git', 'rev-parse', 'HEAD'], cwd=PROJECT, text=True).strip(),
              'checks': {}}
    checks = result['checks']
    files = sorted(p for p in MODULE.rglob('*') if p.is_file()
                   and 'review' not in p.relative_to(MODULE).parts
                   and p.name != 'REVIEW.md'
                   and '__pycache__' not in p.parts)
    inventory = []
    for p in files:
        if p.suffix == '.json':
            read(p)
        elif p.suffix == '.jsonl':
            for line in p.read_text().splitlines():
                json.loads(line, object_pairs_hook=unique,
                           parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))
        elif p.suffix == '.csv':
            rows = list(csv.DictReader(p.open()))
            assert all(None not in x and None not in x.values() for x in rows)
        else:
            p.read_text()
        inventory.append({'path': str(p.relative_to(MODULE)), 'bytes': p.stat().st_size,
                          'sha256': digest(p)})
    with (HERE/'file_inventory.csv').open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['path', 'bytes', 'sha256'])
        writer.writeheader(); writer.writerows(inventory)
    checks['all_files_read_and_structured_files_valid'] = {'files': len(files), 'pass': True}

    hash_pairs = []
    for filename in ('replay_results.json', 'spy_transfer_results.json', 'relative_strength_results.json'):
        hash_pairs += [(filename, path, expected) for path, expected in read(RECON/filename)['hashes'].items()]
    calc = read(RECON/'calculation_results.json')
    hash_pairs += [('calculation_results.json', name, calc[field]) for name, field in
                   [('reconstruct.py', 'code_sha256'), ('smh_price_sample.json', 'input_sha256'),
                    ('chart_targets.json', 'chart_target_sha256')]]
    job = read(MODULE/'data/baseline_job.json')
    hash_pairs += [('baseline_job.json', path, expected) for path, expected in job['source_hashes'].items()]
    hash_pairs += [('baseline_job.json', 'prepare_baseline.py', job['preparation_code_sha256'])]
    mismatches = [(a, b) for a, b, h in hash_pairs if digest(RECON/b) != h]
    assert digest(MODULE/'data/baseline_requests.jsonl') == job['requests_sha256']
    checks['declared_local_hashes'] = {'checked': len(hash_pairs)+1, 'mismatches': mismatches}
    assert not mismatches

    with tempfile.TemporaryDirectory(prefix='soa-review-') as tmp:
        tmp = Path(tmp)
        module_rel = MODULE.relative_to(PROJECT)
        shutil.copytree(MODULE, tmp/module_rel, ignore=shutil.ignore_patterns('review', '__pycache__'))
        shutil.copytree(PROJECT/'04_evaluation', tmp/'04_evaluation', ignore=shutil.ignore_patterns('__pycache__'))
        source = Path('07_research/access_probes/model_timelines_2026-12-06.json')
        (tmp/source).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(PROJECT/source, tmp/source)
        base = tmp/module_rel/'reconstruction'
        tests = {}
        for suite in (str(module_rel/'reconstruction'), '04_evaluation'):
            tests[suite] = execute(tmp, '-m', 'unittest', 'discover', '-s', suite, '-p', 'test_*.py')
        checks['existing_test_suites'] = tests
        tasks = [('reconstruct.py', []), ('derive_episodes.py', []), ('relative_strength.py', []),
                 ('causal_replay.py', []), ('causal_replay.py', ['--instrument', 'SPY']),
                 ('build_diagnostic.py', []), ('prepare_baseline.py', [])]
        for script, args in tasks:
            execute(tmp, str(module_rel/'reconstruction'/script), *args)
        generated = ['reconstruction/'+x for x in
                     ('calculation_results.json', 'relative_strength_results.json', 'replay_results.json',
                      'spy_transfer_results.json', 'diagnostic_inputs.jsonl', 'diagnostic_keys.jsonl',
                      'diagnostic_engineering.json')]
        generated += ['data/baseline_job.json', 'data/baseline_requests.jsonl']
        generated += ['reconstruction/'+name for name in ('development_packets.json','development_keys.json','development_outcomes.json','condition_audit.json','later_followup_results.json','episode_derivation_manifest.json')]
        checks['isolated_rebuild'] = {name: digest(MODULE/name) == digest(tmp/module_rel/name)
                                     for name in generated}
        assert all(checks['isolated_rebuild'].values())

        # A source-schema mutation must never silently become model evidence.
        packets = read(base/'development_packets.json')
        packets[0]['future_outcome'] = {'future_close': 999999, 'review_canary': 'FUTURE_ONLY_CANARY'}
        (base/'development_packets.json').write_text(json.dumps(packets))
        mutation = subprocess.run([sys.executable,str(module_rel/'reconstruction/prepare_baseline.py')],cwd=tmp,capture_output=True,text=True)
        assert mutation.returncode != 0, 'Future field must fail preparation'
        checks['future_field_injection'] = {'rejected': True, 'pass': True,
            'finding': 'Unknown episode fields now fail closed; nested canaries covered by regression tests',
            'original_packets_modified': False}

        # Changed imported calculation code is absent from the replay fingerprint.
        before = read(base/'replay_results.json')
        with (base/'reconstruct.py').open('a') as f:
            f.write('\n# Temporary audit mutation only.\ndef rsi(values, n, smoothing):\n    return 50.0\n')
        shutil.rmtree(base/'__pycache__', ignore_errors=True)
        execute(tmp, str(module_rel/'reconstruction/causal_replay.py'))
        after = read(base/'replay_results.json')
        checks['imported_code_hash_mutation'] = {
            'before': before['opportunity_counts'], 'after': after['opportunity_counts'],
            'declared_hashes_unchanged': before['hashes'] == after['hashes'],
            'pass': before['hashes'] != after['hashes'],
            'finding': 'Changed RSI dependency now changes fingerprint',
            'original_code_modified': False}
        assert before['hashes'] != after['hashes']
        assert before['hashes']['reconstruct.py'] != digest(base/'reconstruct.py')

    series = {ticker: read(RECON/name)['rows'] for ticker, name in
              [('SMH', 'smh_price_sample.json'), ('SPY', 'spy_transfer_sample.json')]}
    closed = set(read(RECON/'calendar_check.json')['closed_weekdays'])
    current, end = date(2025, 1, 2), date(2026, 12, 4)
    expected = []
    while current <= end:
        if current.weekday() < 5 and current.isoformat() not in closed:
            expected.append(current.isoformat())
        current += timedelta(days=1)
    arithmetic_count, max_error = 0, 0.0
    calendars = {}
    with localcontext() as ctx:
        ctx.prec = 40
        for ticker, rows in series.items():
            causal_replay.validate_rows(rows)
            assert all(isinstance(r['volume'], str) and r['volume'].isdigit() for r in rows)
            dates = [r['date'] for r in rows]
            calendars[ticker] = {'rows': len(rows), 'exact_calendar': dates == expected}
            closes = [r['close'] for r in rows]
            for end in range(1, len(rows)+1):
                values = closes[:end]
                for n in (7, 9, 14, 21):
                    for mode in ('wilder', 'cutler'):
                        target = decimal_rsi(values, n, mode)
                        actual = reconstruct.rsi(list(map(float, values)), n, mode)
                        if target is None:
                            assert actual is None
                        else:
                            max_error = max(max_error, abs(target-actual))
                            assert abs(target-actual) < 1e-10
                        arithmetic_count += 1
                for n in (20, 50, 200):
                    if end >= n:
                        target = float(sum(map(Decimal, values[-n:]))/n)
                        actual = reconstruct.sma(list(map(float, values)), n)
                        max_error = max(max_error, abs(target-actual))
                        assert abs(target-actual) < 1e-10
                        arithmetic_count += 1
    checks['independent_decimal_indicators'] = {'comparisons': arithmetic_count,
                                                'maximum_absolute_error': max_error, 'pass': True}
    checks['calendar_and_ohlcv'] = calendars
    assert all(x['exact_calendar'] for x in calendars.values())

    spec = read(RECON/'replay_spec.json')
    accounting = []
    prefix_count = 0
    for ticker, rows in series.items():
        saved = read(RECON/('replay_results.json' if ticker == 'SMH' else 'spy_transfer_results.json'))
        # Independent pivot identification and RSI computation, same declared policy.
        candidates = [i for i in range(spec['warmup_sessions']-5, len(rows)-5)
                      if i >= 5 and all(Decimal(rows[i]['low']) < Decimal(rows[j]['low'])
                      for j in range(i-5, i+6) if i != j)]
        assert candidates == [x['pivot']['index'] for x in saved['pivot_opportunities']]
        for event in saved['pivot_opportunities']:
            p, prev = event['pivot'], event['prior']
            assert p['known_index'] == p['index']+5
            rsi = decimal_rsi([x['close'] for x in rows[:p['index']+1]], 14, 'wilder')
            assert abs(p['rsi14']-rsi) < 1e-10
            eligible = bool(prev and 6 <= p['index']-prev['index'] <= 60
                            and p['low'] < prev['low'] and rsi > prev['rsi14'])
            assert eligible == event['eligible']
            if eligible:
                high = max(Decimal(x['high']) for x in rows[prev['index']+1:p['index']])
                assert float(high) == event['level']
        for scenario in saved['scenarios']:
            c = Decimal(str(scenario['cost_per_side_bps']))/10000
            wealth = Decimal(1)
            trades = scenario['closed_trades']
            for t in trades:
                factor = Decimal(str(t['exit_open']))*(1-c)/(Decimal(str(t['entry_open']))*(1+c))
                assert abs(float(factor-1)-t['return_net']) < 1e-12
                wealth *= factor
            if not scenario['pending']['position']:
                assert abs(float(wealth-1)-scenario['summary']['marked_total_return']) < 1e-12
            accounting.append({'instrument': ticker, 'bps': scenario['cost_per_side_bps'],
                               'closed_trades': len(trades), 'return': float(wealth-1)})
        full = causal_replay.run(rows, spec, causal_replay.detect(rows, spec), 10)
        for end in range(201, len(rows)+1):
            prefix = rows[:end]
            partial = causal_replay.run(prefix, spec, causal_replay.detect(prefix, spec), 10)
            assert partial['equity'] == full['equity'][:len(partial['equity'])]
            prefix_count += 1
    checks['independent_pivot_and_trade_accounting'] = {'pass': True, 'scenarios': accounting}
    checks['all_prefix_equity_both_assets'] = {'comparisons': prefix_count, 'pass': True}

    packets = read(RECON/'development_packets.json')
    outcomes = read(RECON/'development_outcomes.json')
    by_date = {r['date']: r for r in series['SMH']}
    for packet, outcome in zip(packets, outcomes):
        features = reconstruct.features(series['SMH'], packet['last_completed_session'])['values']
        assert all(abs(features[k]-v) < 1e-10 for k,v in packet['tool_features'].items())
        assert all(float(by_date[packet['last_completed_session']][k]) == v for k,v in packet['ohlc'].items())
        if outcome['outcome']['status'] == 'available_in_sample':
            o = outcome['outcome']; last = Decimal(by_date[o['end_session']]['close'])
            for numerator, denominator, field in [(last, Decimal(str(packet['ohlc']['close'])), 'price_return'),
                                                (last, Decimal(str(o['next_open'])), 'next_open_to_end_quote_return')]:
                assert abs(float(numerator/denominator-1)-o[field]) < 1e-12
    checks['packet_features_and_outcomes'] = {'pass': True, 'episodes': len(packets)}
    followup = read(RECON/'later_followup_results.json')
    later = read(RECON/'later_snapshot_access.json')['bounded_price_followup']['response']['rows']
    assert later[0] == by_date['2026-12-04']
    assert followup['later_sessions'] == later[1:]
    assert followup['access_sha256'] == digest(RECON/'later_snapshot_access.json')
    assert len(later[1:]) == 4
    for probe in read(RECON/'ramp_vintage_access.json')['probes']:
        assert hashlib.sha256(probe['response_text'].encode()).hexdigest() == probe['sha256']
    checks['later_overlap_and_retained_vintage_bytes'] = {'pass': True}

    inputs = [json.loads(x) for x in (RECON/'diagnostic_inputs.jsonl').read_text().splitlines()]
    keys = score_diagnostic.starter.read_records(RECON/'diagnostic_keys.jsonl')
    solver = {}
    for item in inputs:
        x, f = item['inputs'], item['family']
        if f == 'divergence':
            answer = dict(divergence_present=x['new_low'] < x['prior_low'] and x['new_rsi14'] > x['prior_rsi14'])
        elif f == 'activation':
            answer = dict(activated=x['close'] > x['level'] and x['close'] >= x['cancel_level'], entry_at_observed_close_allowed=False)
        elif f == 'availability':
            answer = dict(marker_usable=x['confirmation_close_session'] <= x['decision_session'], pivot_date_availability_established=False)
        elif f == 'higher_timeframe':
            answer = dict(confirmed_under_stated_rule=x['daily_reclaim'] and x['weekly_reading_above_threshold'] and x['weekly_bar_complete'])
        elif f == 'option_mechanics':
            payoff = max(7500-x['settlement'], 0)-max(7300-x['settlement'], 0)
            answer = dict(gross_payoff_points=payoff, net_pnl_dollars=x['multiplier']*(payoff-x['debit_points']),
                          maximum_profit_dollars=x['multiplier']*(200-x['debit_points']),
                          maximum_loss_dollars=x['multiplier']*x['debit_points'])
        elif f == 'source_attribution':
            flow = x['flow_evidence']
            answer = dict(named_fund_inflow_supported=bool(flow and flow['qualified'] and flow['institutional_net_inflow_dollars'] > 0), outperformance_alone_proves_flow=False)
        elif f == 'macro_vintage':
            answer = dict(version_usable=datetime.fromisoformat(x['exact_version_first_public'].replace('Z', '+00:00')) <= datetime.fromisoformat(x['decision_cutoff'].replace('Z', '+00:00')),
                          supplied_difference_percentage_points=float(Decimal(str(x['observation_value']))-Decimal(str(x['prior_consensus']))))
        solver[item['case_id']] = {'answer': answer}
    scored = score_diagnostic.evaluate(keys, solver)
    checks['independent_rule_solver'] = {'cases_passed': scored['passed'], 'cases': scored['cases'],
                                         'pairs_passed': scored['paired_diagnostics']['joint_passes'],
                                         'model_calls': 0, 'limit': 'Task-specific arithmetic control, not an expert model'}
    assert scored['passed'] == 14
    malformed = {}
    for label, value in [('null_response', None), ('list_response', []), ('string_response', 'invalid'),
                         ('null_answer', {'answer': None})]:
        response = copy.deepcopy(solver); response['SOA-D01-A'] = value
        try:
            report = score_diagnostic.evaluate(keys, response)
            malformed[label] = {'report_returned': True, 'cases': report['cases'], 'passed': report['passed']}
        except Exception as exc:
            malformed[label] = {'report_returned': False, 'exception': type(exc).__name__, 'message': str(exc)}
    checks['malformed_response_boundary'] = malformed
    assert all(x['report_returned'] and x['cases']==14 for x in malformed.values())
    checks['strict_field_types'] = {
        'bool_as_number_rejected': not score_diagnostic.starter.matches(True, {'expected':1, 'absolute_tolerance':1e-8}),
        'nan_rejected': not score_diagnostic.starter.matches(float('nan'), {'expected':1, 'absolute_tolerance':1e-8}),
        'string_as_bool_rejected': not score_diagnostic.starter.matches('true', {'expected':True})}
    settlements = {7200: 15000, 7300: 15000, 7354: 9600, 7450: 0, 7500: -5000, 7600: -5000}
    for settlement, expected_net in settlements.items():
        actual = 100*(max(7500-settlement, 0)-max(7300-settlement, 0)-50)
        assert actual == expected_net
    checks['independent_option_contract_boundaries'] = {'settlements_tested': len(settlements),
        'pass': True, 'limit': 'Specified European cash settlement only; no actual historical option valuation'}
    rows = series['SMH']
    missing = rows[:230]+rows[231:]
    try:
        causal_replay.validate_rows(missing, expected_sessions=expected)
        missing_accepted=True
    except ValueError:
        missing_accepted=False
    assert not missing_accepted
    accepted_volumes = []
    for volume in (-0.5, 1.5, True):
        altered = copy.deepcopy(rows[:2]); altered[0]['volume'] = volume
        try:
            causal_replay.validate_rows(altered); accepted_volumes.append(volume)
        except (ValueError, TypeError):
            pass
    checks['market_validation_boundary'] = {'deleted_session_accepted': missing_accepted,
        'deleted_session': rows[230]['date'], 'invalid_volumes_accepted': accepted_volumes,
        'pass': not missing_accepted and not accepted_volumes,
        'limit': 'Bounded independently enumerated calendar; not a general exchange/halts engine'}
    assert not accepted_volumes
    checks['briefing_evidence_coverage'] = {
        'all_three_closes_below_all_supplied_smas': all(p['ohlc']['close'] < p['tool_features'][k]
                                                     for p in packets for k in ('SMA20','SMA50','SMA200')),
        'prior_thesis_supplied': [p['case_id'] for p in packets if 'prior_thesis' in p],
        'R3_393_88_present_in_prepared_messages': any('393.88' in x['messages'][1]['content']
            for x in [json.loads(line) for line in (MODULE/'data/baseline_requests.jsonl').read_text().splitlines()]
            if x['case_id'] == 'SOA-R3'),
        'R3_prior_cancellation_in_reference_prose': '393.88 earlier pivot' in (MODULE/'training_and_evaluation.md').read_text(),
        'model_tool_access': job['tools']}
    assert checks['briefing_evidence_coverage']['R3_393_88_present_in_prepared_messages']
    result['original_reviewed_files_unchanged'] = all(digest(MODULE/x['path']) == x['sha256'] for x in inventory)
    assert result['original_reviewed_files_unchanged']
    (HERE/'audit_results.json').write_text(json.dumps(result, indent=2, allow_nan=False)+'\n')
    print(json.dumps({'files':len(files), 'check_groups':len(checks),
                      'arithmetic_comparisons':arithmetic_count, 'rebuilds':len(generated),
                      'output':str(HERE/'audit_results.json')}, indent=2))


if __name__ == '__main__':
    main()
