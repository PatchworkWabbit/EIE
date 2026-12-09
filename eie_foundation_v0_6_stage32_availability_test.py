#!/usr/bin/env python3
"""Fix 2 regression: admission precedes verification; preserve existing archive."""
import hashlib, pathlib, tempfile
import eie_foundation_v0_6_stage32_knowledge_reuse as old
import eie_foundation_v0_6_stage32_availability as new

def frontier(e):
    return (e.ordered_units,e.ordered_turn,e.ordered_spine,e.ordered_stage,e.ordered_lane,len(e.archives['cycles']))

def resources(e):
    returned={r['data']['source_record'] for r in e.archives['zero_returns']}
    assert returned==set(new.sheet_resources(e,e.master_identity)['available_resources'])
    pairs=set()
    for r in e.archives['zero_returns']:
        s=r['data']['source_record'];assert e.address_source[s]==s and (0,s) in e.walk_edges
        for owner in e._resource_owners(r['gid']):
            if owner!=s:
                assert (owner,s) in e.walk_edges and (s,owner) in e.walk_edges
                pairs.add((owner,s))
    assert set(e.roles.values())<=returned and set(e.paths.values())<=returned
    pending={q for q in returned if e._hypothesis(q) and q not in e.provisional_confirmations and not e.provisional_results.get(q)}
    return len(returned),len(pairs),len(pending)

def initialize(m):
    e=m.Engine()
    for c in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable'):e.event(c,[])
    e.event('ordered',[8])
    for c in ('return-coverage','knowledge-connect','knowledge-reuse'):e.event(c,[])
    return e

if __name__=='__main__':
    sha=hashlib.sha256(pathlib.Path(old.__file__).read_bytes()).hexdigest()
    with tempfile.TemporaryDirectory() as td:
        path=str(pathlib.Path(td)/'existing.json');e=initialize(old)
        # A bounded physical archive; longer structural test follows.
        old.save(e,path);prefix=e.records[:];prior=set(e.nested_seen)
        t=new.load(path);assert t.records==prefix and not t.resource_availability_enabled
        t.event('resource-availability',[]);assert t.records[:-1]==prefix and t.roles==e.roles and frontier(t)==frontier(e)
        assert t.provisional_confirmations==e.provisional_confirmations and t.provisional_results==e.provisional_results
        print('PASS same-file activation:',len(prefix),'historical records untouched; no new mathematical role, confirmation or path',flush=True)
        print('PASS source resources, direct reciprocal owner links, unconfirmed sources:',resources(t),flush=True)
        hypotheses=[r for r in t.archives['shape_trials'] if any(t._hypothesis(q) for q in r['data']['shape_sources'])]
        for r in hypotheses:assert (r['gid'],tuple(r['data']['shape_sources'])) in t.nested_seen
        added=set(t.nested_seen)-prior
        print('Original hypothesis-bearing trials:',len(hypotheses),'; newly admitted original configurations:',len(added),flush=True)
        zn=next(r['data']['slot_record'] for r in t.archives['zero_returns'] if r['data']['slot_record']!=t.master_identity)
        assert new.sheet_resources(t,zn)['available_resources']==new.sheet_resources(t,t.master_identity)['available_resources']
        assert new.sheet_resources(t,zn)['direct_resources']
        new.save(t,path);u=new.load(path);assert u.records==t.records and u.walk_edges==t.walk_edges and u.nested_seen==t.nested_seen
        assert new.historical_sheet(u,path,zn,True)['operational_resources']==new.sheet_resources(u,zn)
        assert new.master_sheet(u)['operational_resources']==new.sheet_resources(u,u.master_identity)
        print('PASS actual ZN and master sheet resource views, original return IDs; same archive replay',flush=True)
        t.event('ordered',[4]);u.event('ordered',[4]);e.event('ordered',[4])
        assert frontier(t)==frontier(e)==frontier(u) and t.states==e.states
        assert [new.structural_record(r) for r in t.records]==[new.structural_record(r) for r in u.records]
        assert u.records[:len(prefix)]==prefix
        print('PASS continued master progression:',len(u.paths),'paths;',len(u.archives['cycles']),'cycles',flush=True)
        print('PASS resources after continuation:',resources(u),flush=True)
        for r in u.archives['shape_trials']:
            if any(u._hypothesis(q) for q in r['data']['shape_sources']):assert (r['gid'],tuple(r['data']['shape_sources'])) in u.nested_seen
        new.save(u,path);v=new.load(path);assert v.records==u.records and v.walk_edges==u.walk_edges and v.nested_seen==u.nested_seen
        print('PASS full replay after continuation:',len(v.records),'stamped records',flush=True)
    # Separate structural run: preserve actual discovered hypotheses without
    # fabricating a candidate or manually injecting a desired expression.
    a=old.Engine(replay=True)
    for c in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable'):a.event(c,[])
    a.event('ordered',[8])
    for c in ('return-coverage','knowledge-connect','knowledge-reuse'):a.event(c,[])
    for _ in range(9):a.event('ordered',[8])
    b=new.Engine(replay=True)
    for r in a.archives['events']:b.event(r['data']['command'],r['data']['args'])
    assert b.records==a.records
    prior=set(b.nested_seen);n=len(b.records);confirmed=b.provisional_confirmations.copy()
    b.event('resource-availability',[])
    assert b.records[:n]==a.records and b.provisional_confirmations==confirmed
    pending=resources(b);assert pending[2]>0
    hypotheses=[r for r in b.archives['shape_trials'] if any(b._hypothesis(q) for q in r['data']['shape_sources'])]
    for r in hypotheses:assert (r['gid'],tuple(r['data']['shape_sources'])) in b.nested_seen
    added=set(b.nested_seen)-prior
    print('80-tick structural test:',pending,'source resources, owner links, unconfirmed sources;',len(hypotheses),'hypothesis-bearing trials;',len(added),'newly admitted original configurations',flush=True)
    for g,seq in sorted(added):print('  admitted original trial',g,'with source IDs',seq,flush=True)
    assert added
    assert hashlib.sha256(pathlib.Path(old.__file__).read_bytes()).hexdigest()==sha
    print('PASS previous source unchanged. Existing observer, scheduler and execution semantics retained. No fresh archive. Availability is tested, not exhaustive execution or emergence.',flush=True)
