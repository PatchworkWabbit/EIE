"""Regression for literal mixed recipes and witnessed I/S role connections."""
import hashlib, tempfile, sys
from pathlib import Path
import eie_foundation_v0_6_stage42_fix4_capacity as old
import eie_foundation_v0_6_stage43_fix4_recipe_roles as new
from eie_foundation_v0_6_stage40_fix4_execution_test import init, structure

def start(m, structural=False):
    e=init(m.Engine,structural)
    for cmd in ('structural-execution-enable','closed-result-reuse-enable','archive-capacity-enable'):
        e.event(cmd,[])
    return e

def check(e):
    transitions=[]
    for action in ('I','S'):
        role=e.roles[action]
        for g,(r,ins,outs) in e.shape_by_witness.items():
            if r!=role:continue
            row=e._existing(g)
            if row['family']!='paths':continue
            d=row['data'];p=e._existing(d['parent']);x=e._existing(d['execution'])['data']
            assert ins==[p['gid']] and outs==[g]
            assert p['data']['recipe']+action==d['recipe']
            assert x['before']==p['data']['state'] and x['after']==d['state'] and x['action']==action
            transitions.append((action,g))
    splits=[]
    for row in e.archives['shape_splits']:
        d=row['data']
        if d['kind']!='witnessed mixed action expansion':continue
        target=e._existing(d['path'])['data']['recipe']
        assert set(target)=={'I','S'}
        assert ''.join(e._existing(p)['data']['recipe'] for p in d['shape_components'])==target
        assert len(d['shape_slots'])==len(target)
        assert any(x['data']['shape_record']==row['gid'] and x['data'].get('result_path')==d['path'] for x in e.archives['shape_merges'])
        splits.append(target)
    return transitions,splits

def main():
    digest=hashlib.sha256(Path(old.__file__).read_bytes()).hexdigest()
    if '--physical-only' not in sys.argv:
        a=start(old,True);b=start(new,True);b.event('recipe-roles-enable',[])
        for _ in range(7):
            a.event('ordered',[4]);b.event('ordered',[4]);assert a.states==b.states
        t,s=check(b);assert t and s
        print('PASS matched 28 ticks; identical primitive state maps:',len(b.paths),'paths;',len(b.archives['cycles']),'master cycles',flush=True)
        print('PASS transition witnesses:',len(t),'I:',sum(x[0]=='I' for x in t),'S:',sum(x[0]=='S' for x in t),flush=True)
        print('PASS mixed literal splits with inverse mergers:',s,flush=True)
        print('Archive records:',len(b.records),flush=True)
    if '--structural-only' in sys.argv:return
    with tempfile.TemporaryDirectory() as td:
        p=str(Path(td)/'archive.json')
        a=start(old);a.event('ordered',[8]);old.save(a,p)
        b=new.load(p);prefix=list(b.records);assert prefix==a.records
        b.event('recipe-roles-enable',[]);b.event('ordered',[4]);assert b.records[:len(prefix)]==prefix
        new.save(b,p);c=new.load(p)
        assert c.records==b.records and c.shape_by_witness==b.shape_by_witness and c.walk_edges==b.walk_edges
        assert c.sheet_master_returns==b.sheet_master_returns
        print('PASS same-file migration and exact physical replay:',len(prefix),'historical;',len(c.records),'total stamped records',flush=True)
        b.event('ordered',[1]);c.event('ordered',[1]);assert structure(b)==structure(c)
        print('PASS deterministic continuation',flush=True)
    assert hashlib.sha256(Path(old.__file__).read_bytes()).hexdigest()==digest
    print('PASS Stage 42 source unchanged',flush=True)
    print('LIMIT: literal decomposition and transition lookup; not arbitrary live action composition, symbolic coordinate discovery or general callable execution.',flush=True)
if __name__=='__main__':main()
