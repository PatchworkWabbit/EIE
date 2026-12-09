#!/usr/bin/env python3
"""Fix 2: use of repaired relationships, not just graph membership.
No manual expression targets, queue injection, new slots, or arithmetic results.
Run alongside the Stage 32 source and its earlier regression dependencies.
"""
import pathlib, tempfile, hashlib, collections
import eie_foundation_v0_6_stage32_knowledge as old
import eie_foundation_v0_6_stage32_knowledge_reuse as new
from eie_foundation_v0_6_stage31_return_continuity_test import build, frontier, coverage, sheets
from eie_foundation_v0_6_stage32_knowledge_test import required, verify

def activate(e):
    missing={frozenset((a,b)) for a,b in required(e) if (a,b) not in e.walk_edges}
    e.event('knowledge-connect',[])
    e.event('knowledge-reuse',[])
    return missing

def used_repaired(e,n,missing):
    return [r for r in e.archives['shape_trials'] if r['gid']>n and 'walk_witness' in r['data'] and frozenset((r['data']['walk_from'],r['data']['walk_to'])) in missing]

def return_addresses(e):
    # All returned associations remain available to the ordinary blank marker.
    for r in e.archives['zero_returns']:
        q=r['data']['source_record']
        assert e.address_source[q]==q and (0,q) in e.walk_edges and (q,0) in e.walk_edges
    return len({r['data']['source_record'] for r in e.archives['zero_returns']})

if __name__=='__main__':
    digest=hashlib.sha256(pathlib.Path(old.__file__).read_bytes()).hexdigest()
    assert new.VERSION==old.VERSION and new.ARCHIVE==old.ARCHIVE
    with tempfile.TemporaryDirectory() as td:
        path=str(pathlib.Path(td)/'existing.json')
        e=build(old,8);e.event('return-coverage',[]);e.event('knowledge-connect',[])
        old.save(e,path);prefix=e.records[:];edges=e.walk_edges.copy()
        t=new.load(path);assert t.records==prefix and not t.knowledge_reuse_enabled
        t.event('knowledge-reuse',[])
        assert t.records[:-1]==prefix and t.walk_edges==edges and t.roles==e.roles and t.paths==e.paths and frontier(t)==frontier(e)
        new.save(t,path);u=new.load(path);assert t.records==u.records and u.knowledge_reuse_enabled
        t.event('ordered',[4]);u.event('ordered',[4]);e.event('ordered',[4]);assert list(map(new.structural_record,t.records))==list(map(new.structural_record,u.records));assert frontier(u)==frontier(e) and u.paths.keys()==e.paths.keys()
        coverage(u);verify(u);new.save(u,path);v=new.load(path);assert v.records==u.records and v.walk_edges==u.walk_edges;sheets(v,path)
        print('PASS same archive upgrade, old history unchanged, reciprocal sheets, same master frontier and deterministic continuation',flush=True)
    # Longer autonomous workload with timestamps and no manual associations.
    x=build(new,8);x.event('return-coverage',[]);missing=activate(x);n=len(x.records)
    y=old.Engine(replay=True)
    for c in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable'):y.event(c,[])
    y.event('ordered',[8]);y.event('return-coverage',[]);y.event('knowledge-connect',[]);baseline_n=len(y.records)
    for _ in range(7):
        x.event('ordered',[8]);y.event('ordered',[8])
    assert frontier(x)==frontier(y) and x.states==y.states
    used=used_repaired(x,n,missing);base=used_repaired(y,baseline_n,missing)
    assert used, 'No actual autonomous traversals of repaired edges'
    obs={r['data']['traversal_event']:r for r in x.archives['traversals']}
    core={r['data']['core_occurrence']:r for r in x.archives['core_witnesses']}
    recognized=[]
    for r in used:
        d=r['data'];a,b=d['walk_from'],d['walk_to'];w=d['walk_witness'];assert x.walk_edges[a,b]==w and x.walk_edges[b,a]==w
        assert b in d['shape_sources']
        assert any(x._existing(q)['data']['source_record']==b for q in d['binding_records'])
        assert any(x._existing(q)['data']['source_record']==b and ('zero_returns',str(q)) in x.keys for q in d['binding_records'])
        if r['gid'] in obs:
            for cr in x.archives['core_observations']:
                if obs[r['gid']]['gid'] in cr['data']['core_events'] and cr['gid'] in core:recognized.append((r['gid'],obs[r['gid']]['gid'],core[cr['gid']]['gid']))
        print('Autonomous repaired-edge trial',r['gid'],a,'->',b,'family',x._existing(b)['family'],'witness',w,'slots',d['shape_sources'],flush=True)
    assert recognized, 'No existing pattern/role index witness for repaired traversal'
    print('PASS',len(used),'actual repaired-edge association trials; baseline',len(base),';',len(recognized),'linked indexed core witnesses',flush=True)
    for row in recognized[:5]:print('  trial, observation, indexed witness:',row,flush=True)
    print('PASS',return_addresses(x),'distinct returned source addresses; all existing roles and pathways are included',flush=True)
    print('Matched frontier:',len(x.paths),'paths;',len(x.archives['cycles']),'master cycles; archive records',len(x.records),flush=True)
    print('Role-bearing trials:',sum(any(q is not None and x._existing(q)['family']=='roles' for q in r['data']['shape_sources']) for r in x.archives['shape_trials'] if r['gid']>n),flush=True)
    print('Existing live executions after activation:',sum(r['gid']>n for r in x.archives['workspace_executions']),flush=True)
    print('Blank seed trials:',sum(r['gid']>n and all(q is None for q in r['data']['shape_sources']) for r in x.archives['shape_trials']),flush=True)
    rebuilt=new.replay(x.records);assert rebuilt.walk_edges==x.walk_edges and rebuilt.knowledge_reuse_enabled
    print('PASS full deterministic rebuild with original timestamps and hashes:',len(x.records),'records',flush=True)
    assert hashlib.sha256(pathlib.Path(old.__file__).read_bytes()).hexdigest()==digest
    print('PASS previous source unchanged',digest,flush=True)
    print('LIMITS: autonomous use of repaired explicit edges in real slot bindings and existing pattern/witness indexing demonstrated; not every source has been visited, and arbitrary role execution/closed expression results are not established. Existing scheduler, role evaluator and ray observer unchanged. Physical persistence tested on bounded archive. No new mathematical primitive or result rule.',flush=True)
    # Optional longer structural run: ordinary events only; no physical clocks.
    import sys
    if '--extended' in sys.argv:
        z=new.Engine(replay=True)
        for c in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable'):z.event(c,[])
        z.event('ordered',[8]);z.event('return-coverage',[]);missing=activate(z);n=len(z.records)
        for j in range(23):
            z.event('ordered',[8])
            blank=[r for r in z.archives['shape_trials'] if r['gid']>n and 'walk_witness' in r['data'] and r['data']['walk_from'] is None]
            if blank and len(z.records)>150000:break
        print('Extended structural run:',8+(j+1)*8,'ticks;',len(z.records),'records;',len(blank),'blank transitions')
        for r in blank:
            d=r['data'];assert (0,d['walk_to']) in z.walk_edges and z.walk_edges[0,d['walk_to']]==d['walk_witness'];assert d['walk_to'] in d['shape_sources'];assert any(z._existing(q)['data']['source_record']==d['walk_to'] for q in d['binding_records'])
            print('Blank trial:',r['gid'],d['walk_to'],d['shape_sources'],z._existing(d['walk_to'])['family'])
        assert blank
        print('Repaired-edge trials:',len(used_repaired(z,n,missing)),'returned addresses:',return_addresses(z))
        print('PASS unassigned slot acquired an archived association through existing return edge; no new slots or selected target')
