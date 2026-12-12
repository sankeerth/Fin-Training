"""Shared cross-route split guard. Does not create independent custody."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent

def validate(registry,training_ids=(),evaluation_ids=()):
    records=registry['records'];ids={};groups={}
    for row in records:
        if row['case_id'] in ids:raise ValueError('Duplicate registry ID')
        ids[row['case_id']]=row
        if row['partition'] not in ('public_development','training','validation','protected_test'):
            raise ValueError('Unknown partition')
        groups.setdefault(row['group_id'],set()).add(row['partition'])
    if any(len(x)!=1 for x in groups.values()):raise ValueError('Related group crosses partitions')
    if (set(training_ids)|set(evaluation_ids))-set(ids):raise ValueError('Unregistered selection')
    train_groups={ids[x]['group_id'] for x in training_ids};eval_groups={ids[x]['group_id'] for x in evaluation_ids}
    if train_groups & eval_groups:raise ValueError('Training/evaluation group overlap across routes')
    if any(ids[x]['partition']!='training' for x in training_ids):raise ValueError('Only accepted training partition can enter SFT')
    if any(ids[x]['partition']!='protected_test' for x in evaluation_ids):raise ValueError('Public/validation cases are not protected tests')
    if evaluation_ids and not all(registry['protected_custody'].get(k) for k in ('owner','store')):
        raise ValueError('Protected custody is unassigned')
    return dict(records=len(ids),groups=len(groups),protected=sum(x['partition']=='protected_test' for x in records),status='Identity/partition guard only; no source/label acceptance or custody certification')

if __name__=='__main__':print(json.dumps(validate(json.loads((ROOT.parent/'data/split_registry.json').read_text())),indent=2))
