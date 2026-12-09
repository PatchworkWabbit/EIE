#!/usr/bin/env python3
"""Fix 3: real splitter slots inherit the existing return map and core splits.
Physical same-file regression plus autonomous structural run; no target equations.
A separate direct association probe tests admission, not emergent results.
"""
import hashlib, pathlib, tempfile
import eie_foundation_v0_6_stage32_availability as old
import eie_foundation_v0_6_stage33_slots as new

COMMANDS=('zero-enable','zn-enable','role-enable','expression-enable','shape-enable',
          'return-coverage','knowledge-connect','knowledge-reuse','resource-availability')
def frontier(e):
    return (e.ordered_units,e.ordered_turn,e.ordered_spine,e.ordered_stage,e.ordered_lane,len(e.archives['cycles']),e.states)
def init(m,structural=False):
    e=m.Engine(replay=structural)
    for c in COMMANDS:e.event(c,[])
    return e

def audit_returns(e):
    returned={r['data']['source_record'] for r in e.archives['zero_returns']}
    eligible={r['gid'] for r in e.records if r['family']!='events' and not e._coverage_bookkeeping(r)}
    assert eligible<=returned, (len(eligible-returned),list(sorted(eligible-returned))[:5])
    assert set(new.sheet_resources(e,e.master_identity)['available_resources'])==returned
    assert set(e.roles.values())<=returned and set(e.paths.values())<=returned
    for r in e.archives['zero_returns']:
        g=r['gid'];s=r['data']['source_record'];assert s in e.address_source and (0,s) in e.walk_edges and (s==e.master_identity or (e.master_identity,s) in e.walk_edges)
        for owner in e._resource_owners(g):
            if owner!=s:assert (owner,s) in e.walk_edges and (s,owner) in e.walk_edges
    hypotheses=[r for r in e.archives['shape_trials'] if any(e._hypothesis(q) for q in r['data']['shape_sources'])]
    for r in hypotheses:assert (r['gid'],tuple(r['data']['shape_sources'])) in e.nested_seen
    return returned,len(hypotheses)

def audit_slots(e,returned):
    slots=set();configs=set();pending=set();observed=set();core=set()
    for shape,q in e.shape_frontiers.items():
        pending.update((shape,t[0]) for t in q)
    for t in e.archives['shape_trials']:
        d=t['data'];observed.add((d['shape_record'],tuple(0 if q is None else q for q in d['shape_sources'])))
    for r in e.archives['shape_splits']:
        g=r['gid'];d=r['data'];ids=d['shape_slots'];slots.update(ids)
        assert len(set(ids))==len(ids)
        assert g in e.shape_trials_queue
        for slot in ids:
            assert e._slot_descriptor(slot)['accept_family']=='*'
            assert all((slot,q) in e.walk_edges and (q,slot) in e.walk_edges for q in (0,e.master_identity,g))
        for seq in (tuple(d['shape_components']),tuple(0 for _ in ids)):
            assert seq in e.shape_config_seen[g]
            configs.add((g,seq))
    for r in e.archives['core_splits']:
        d=r['data'];g=d['core_capacity'];seq=tuple(d['core_parts']);core.add((g,seq))
        assert seq in e.shape_config_seen[g]
        assert all((slot,source) in e.walk_edges for slot,source in zip(d['shape_slots'],seq))
    # Existing shared marker is the source of every unassigned slot's options.
    # Check actual traversal chain, not simply a displayed list.
    chain=set();previous=None
    while (0,previous) in e.walk_next:
        q=e.walk_next[0,previous];assert q not in chain;chain.add(q);previous=q
    assert returned<=chain
    assert configs|core <= pending|observed, (len((configs|core)-(pending|observed)), list((configs|core)-(pending|observed))[:3])
    return len(slots),len(core),len(core&observed),len(core&pending),len(chain)

if __name__=='__main__':
    sha=hashlib.sha256(pathlib.Path(old.__file__).read_bytes()).hexdigest()
    with tempfile.TemporaryDirectory() as td:
        path=str(pathlib.Path(td)/'existing.json')
        a=init(old);a.event('ordered',[8]);old.save(a,path)
        prefix=a.records[:];f=frontier(a)
        b=new.load(path);assert b.records==prefix and not b.slot_availability_enabled
        resources,h=audit_returns(b);print('PASS Fix 1/2 baseline:',len(resources),'returned resources; all eligible source records and registered roles/pathways linked; hypotheses:',h,flush=True)
        b.event('slot-availability',[]);assert b.records[:len(prefix)]==prefix and frontier(b)==f and a.roles==b.roles and a.zero_active==b.zero_active
        print('PASS same-archive activation:',len(prefix),'historical stamped records unchanged',flush=True)
        print('PASS existing slot and core split connectivity:',audit_slots(b,audit_returns(b)[0]),flush=True)
        new.save(b,path);c=new.load(path);assert c.records==b.records and c.walk_edges==b.walk_edges and c.shape_config_seen==b.shape_config_seen and c.shape_frontiers==b.shape_frontiers
        a.event('ordered',[8]);b.event('ordered',[8]);c.event('ordered',[8]);assert frontier(a)==frontier(b)==frontier(c)
        assert [new.structural_record(r) for r in b.records]==[new.structural_record(r) for r in c.records]
        resources,h=audit_returns(c);print('PASS continued master, Fix 1/2 resource coverage:',len(resources),'returned resources; hypotheses:',h,flush=True)
        print('PASS existing and newly earned slots:',audit_slots(c,resources),flush=True)
        new.save(c,path);d=new.load(path);assert d.records==c.records and d.walk_edges==c.walk_edges and d.shape_frontiers==c.shape_frontiers
        print('PASS same-file deterministic replay after continuation:',len(d.records),'stamped records;',len(d.paths),'paths;',len(d.archives['cycles']),'cycles',flush=True)
    a=init(old,True)
    for _ in range(6):a.event('ordered',[8])
    b=new.Engine(replay=True)
    for r in a.archives['events']:b.event(r['data']['command'],r['data']['args'])
    assert a.records==b.records
    old_configs={(r['data']['core_capacity'],tuple(r['data']['core_parts'])) for r in b.archives['core_splits']}
    previously={k for k in old_configs if k[1] in b.shape_config_seen.get(k[0],set())}
    b.event('slot-availability',[])
    print('48-tick archive: core configurations already admitted before fix:',len(previously),'/',len(old_configs),'after:',len(old_configs),flush=True)
    print('PASS structural slot access:',audit_slots(b,audit_returns(b)[0]),flush=True)
    for _ in range(4):
        a.event('ordered',[8]);b.event('ordered',[8]);assert frontier(a)==frontier(b)
    resources,h=audit_returns(b);slots=audit_slots(b,resources)
    families={b._existing(q)['family'] for q in resources}
    print('80-tick autonomous structural test:',len(b.records),'records;',len(resources),'returned resources;',len(families),'resource families;',h,'hypothesis-bearing trials;',len(b.paths),'paths;',len(b.archives['cycles']),'cycles',flush=True)
    print('PASS slots, distinct core configurations, visited, pending, blank neighbors:',slots,flush=True)
    # Direct admission probe using real discovered resource IDs; no math result is supplied.
    # This does not form part of the autonomous replay or persisted test archive.
    shape=next(r['gid'] for r in b.archives['shape_splits'] if len(r['data']['shape_slots'])==2)
    by_family={}
    for q in sorted(resources):by_family.setdefault(b._existing(q)['family'],q)
    samples=list(by_family.values())
    assert {'paths','roles','core_functions','core_fragments','workspace_routes','pattern_candidates'}<=set(by_family)
    for source in samples:
        for seq in ([source,None],[None,source]):
            trial=b._shape_candidate(shape,seq)
            assert b._existing(trial)['data']['shape_sources']==seq
    print('PASS isolated admission probe in both independent slots:',len(samples),'record families;',len(samples)*2,'configurations, no result or verification required',flush=True)
    print('  Families:',', '.join(sorted(by_family)),flush=True)
    assert hashlib.sha256(pathlib.Path(old.__file__).read_bytes()).hexdigest()==sha
    print('PASS previous source unchanged; no new slots, selector, scheduler, arithmetic, or execution semantics introduced. Availability is not a claim of verified mathematical output.',flush=True)
