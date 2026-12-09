#!/usr/bin/env python3
"""Character-sheet expansion regression. No generated mathematical results."""
import hashlib
from pathlib import Path
import tempfile
import eie_foundation_v0_6_stage33_slots as old
import eie_foundation_v0_6_stage34_character_recall as new

COMMANDS=('zero-enable','zn-enable','role-enable','expression-enable','shape-enable',
          'return-coverage','knowledge-connect','knowledge-reuse','resource-availability','slot-availability')

def init(m,structural=False):
    e=m.Engine(replay=structural)
    for command in COMMANDS:e.event(command,[])
    return e

def audit(e):
    master={};local={};owners={}
    for r in e.archives['zero_returns']:
        gid=r['gid'];source=r['data']['source_record']
        master.setdefault(source,[]).append(gid)
        peers=e._resource_owners(gid);owners[gid]=tuple(peers)
        for owner in peers:
            if owner!=e.master_identity:local.setdefault(owner,{}).setdefault(source,[]).append(gid)
    assert e.sheet_master_returns==master
    assert e.sheet_local_returns==local
    assert e.sheet_return_owners==owners
    assert new.sheet_resources(e,e.master_identity)['available_resources']==master
    for owner,rows in local.items():
        for source,returns in rows.items():
            for ret in returns:assert owner in owners[ret]
    for owner in local:
        for source in list(local[owner])[:1]:
            r=e.recall_resource(owner,source)
            assert r['record'] is e._existing(source)
            assert list(r['local_returns'])==local[owner][source]
            assert list(r['master_returns'])==master[source]
    assert set(master)<=set(e.address_source)
    assert all((0,q) in e.walk_edges for q in master)
    return len(master),len(local),sum(len(x) for x in local.values()),len(owners)

def structural(e):return [new.structural_record(r) for r in e.records]

def main():
    original=hashlib.sha256(Path(old.__file__).read_bytes()).hexdigest()
    with tempfile.TemporaryDirectory() as td:
        path=str(Path(td)/'archive.json')
        a=init(old);a.event('ordered',[8]);old.save(a,path)
        b=new.load(path)
        assert b.records==a.records
        print('PASS existing Stage 33 archive loaded exactly:',len(b.records),'stamped records',flush=True)
        print('PASS initial rebuilt master resources, local identities, local source pairs, return witnesses:',audit(b),flush=True)
        old_resources=set(b.sheet_master_returns)
        calls=[]
        recall=b.recall_resource
        def observed(owner,source):
            r=recall(owner,source)
            calls.append((owner,source,bool(r['master_returns'])))
            return r
        b.recall_resource=observed
        a.event('ordered',[8]);b.event('ordered',[8])
        assert structural(a)==structural(b)
        assert old_resources<set(b.sheet_master_returns)
        assert any(x[2] for x in calls)
        print('PASS continued autonomous exploration, unchanged structural records:',len(b.records),'records;',len(b.paths),'paths;',len(b.archives['cycles']),'cycles',flush=True)
        print('PASS automatic expansion:',audit(b),'; new resources:',len(set(b.sheet_master_returns)-old_resources),flush=True)
        print('PASS actual association calls through character recall:',len(calls),'; with prior return:',sum(x[2] for x in calls),flush=True)
        new.save(b,path);c=new.load(path)
        assert c.records==b.records and c.sheet_master_returns==b.sheet_master_returns and c.sheet_local_returns==b.sheet_local_returns and c.walk_edges==b.walk_edges
        print('PASS same-file physical save/load and complete resource view reconstruction:',len(c.records),'stamped records',flush=True)
    b=init(new,True)
    for _ in range(4):b.event('ordered',[8])
    print('PASS 32-tick structural run:',audit(b),'; record families:',len({b._existing(q)['family'] for q in b.sheet_master_returns}),flush=True)
    shape=next(r['gid'] for r in b.archives['shape_splits'] if len(r['data']['shape_slots'])==2)
    slots=b._existing(shape)['data']['shape_slots']
    picks=[]
    for owner,rows in b.sheet_local_returns.items():
        if owner in slots:continue
        for source in rows:
            if source not in [x[1] for x in picks] and b._existing(source)['family'] in ('paths','roles','core_fragments','core_functions'):
                picks.append((owner,source));break
        if len(picks)==2:break
    assert len(picks)==2 and picks[0][0]!=picks[1][0]
    for owner,source in picks:
        assert b.recall_resource(owner,source)['local_returns']
    ids=[b.recall_resource(owner,source)['record']['gid'] for owner,source in picks]
    trial=b._shape_candidate(shape,ids)
    assert b._existing(trial)['data']['shape_sources']==ids
    for slot,source in zip(slots,ids):assert b.recall_resource(slot,source)['local_returns']
    print('PASS separate two-character recall/construction probe: source sheets and resources',picks,'-> slots',slots,'-> trial',trial,flush=True)
    assert hashlib.sha256(Path(old.__file__).read_bytes()).hexdigest()==original
    print('PASS original source unchanged. No new archive event, mathematical rule, selector, quota or execution rule.',flush=True)
    print('LIMIT: resources expand on actual returns; remaining coverage sweep still runs at command boundaries. Existing scheduler and specialised execution/recognition remain unchanged.',flush=True)

if __name__=='__main__':main()
