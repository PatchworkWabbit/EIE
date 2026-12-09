#!/usr/bin/env python3
import hashlib,tempfile
from pathlib import Path
import eie_foundation_v0_6_stage38_fix2_recall as old
import eie_foundation_v0_6_stage39_fix3_expressions as new
COMMANDS=('zero-enable','zn-enable','role-enable','expression-enable','shape-enable','return-coverage','knowledge-connect','knowledge-reuse','resource-availability','slot-availability','character-links','immediate-sheet-expansion')
def init(cls,structural=False):
    e=cls(replay=structural)
    for cmd in COMMANDS:e.event(cmd,[])
    return e

def check(e):
    rows=[r for r in e.archives['shape_merges'] if r['data'].get('closed_expression')]
    assert rows
    trials=[r for r in e.archives['shape_trials'] if 'shape_sources' in r['data']]
    full=[r for r in trials if all(q is not None for q in r['data']['shape_sources'])]
    assert {r['data']['shape_application'] for r in rows}=={r['gid'] for r in full}
    role=e.roles['boundary'];assert e._existing(role)['data']['evidence']==rows[0]['gid']
    families=set();mixed=0;nested=0
    outputs={r['data']['output_context'] for r in rows};mergers={r['gid'] for r in rows}
    for row in rows:
        d=row['data'];g=row['gid'];trial=e._existing(d['shape_application']);out=e._existing(d['output_context'])
        assert d['shape_components']==trial['data']['shape_sources']==out['data']['shape_components']
        assert d['shape_slots']==e._existing(d['shape_record'])['data']['shape_slots']
        assert out['family']=='zn' and 'result_path' not in d and d['boundary_notation']=='()'
        assert g in e.sheet_master_returns and g in e._character_parts(out['gid'])
        assert e.recall_resource(out['gid'],g)['record'] is row
        assert e.walk_edges[g,role]==e.walk_edges[role,g]
        for q in d['shape_components']:
            assert e.recall_resource(out['gid'],q)['record'] is e._existing(q)
            assert (out['gid'],q) in e.walk_edges
        fs={e._existing(q)['family'] for q in d['shape_components']};families.update(fs);mixed+=len(fs)>1
        nested+=bool(set(d['shape_components'])&(outputs|mergers))
    print('PASS fully occupied trials closed:',len(rows),'mixed:',mixed,'families:',sorted(families),'nested references:',nested,'open trials:',len(trials)-len(full),flush=True)
    print('Boundary role #'+str(role),'first closure #'+str(rows[0]['gid']),flush=True)
    return mixed

def main():
    before=hashlib.sha256(Path(old.__file__).read_bytes()).hexdigest()
    a=init(old.Engine,True);b=init(new.Engine,True);b.event('closed-expression-enable',[])
    for i in range(4):
        a.event('ordered',[8]);b.event('ordered',[8]);assert a.states==b.states
        print('Ticks',8*(i+1),'records',len(b.records),flush=True)
    assert check(b)>0
    print('PASS unchanged master state map:',len(b.paths),'paths;',len(b.archives['cycles']),'cycles',flush=True)
    with tempfile.TemporaryDirectory() as td:
        p=str(Path(td)/'archive.json');a=init(old.Engine);a.event('ordered',[12]);old.save(a,p)
        b=new.load(p);assert a.records==b.records
        prefix=list(b.records);b.event('closed-expression-enable',[]);assert b.records[:len(prefix)]==prefix
        b.event('ordered',[4]);check(b);new.save(b,p);c=new.load(p)
        assert c.records==b.records and c.walk_edges==b.walk_edges and c.sheet_master_returns==b.sheet_master_returns
        print('PASS same-file migration, historical prefix:',len(prefix),'physical replay:',len(c.records),flush=True)
        b.event('ordered',[4]);c.event('ordered',[4]);assert [(r['family'],r['key'],r['data']) for r in b.records]==[(r['family'],r['key'],r['data']) for r in c.records]
        check(c);print('PASS deterministic continuation',flush=True)
        # Direct construction probe, not an autonomous discovery: recall an
        # earlier closed ZN and the earned boundary role into two existing slots.
        inner=next(r for r in c.archives['shape_merges'] if r['data'].get('closed_expression'))
        shape=next(r for r in c.archives['shape_splits'] if len(r['data']['shape_slots'])==2 and not any(q in c.zero_active for q in r['data']['shape_slots']))
        sources=[inner['data']['output_context'],c.roles['boundary']]
        slots=shape['data']['shape_slots']
        for slot,source in zip(slots,sources):c.event('zero-bind',[slot,source])
        c.event('shape-evaluate',[shape['gid']])
        outer=next(r for r in reversed(c.archives['shape_merges']) if r['data'].get('closed_expression') and r['data']['shape_components']==sources)
        assert outer['data']['output_context']!=inner['data']['output_context']
        assert c._existing(inner['data']['output_context'])['data']['shape_components']==inner['data']['shape_components']
        for slot in slots:c.event('zero-release',[slot])
        check(c)
        print('PASS direct nested construction: inner #'+str(inner['gid'])+' outer #'+str(outer['gid'])+'; original inner boundary preserved',flush=True)
        # The additional full physical replay of this nested probe exceeded
        # the execution limit in two attempts. The earlier physical test passed.
        print('LIMIT: physical replay of the separate nested probe not completed within execution limit.',flush=True)
    assert hashlib.sha256(Path(old.__file__).read_bytes()).hexdigest()==before
    print('PASS original source unchanged:',before,flush=True)
    print('LIMIT: structural closure, not arbitrary execution or numeric correctness. Existing literal mergers and nested reduction rules retained.',flush=True)
if __name__=='__main__':main()
