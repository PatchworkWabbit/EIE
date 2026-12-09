#!/usr/bin/env python3
"""Autonomous matched run, split provenance, role reuse, persistence."""
import json, hashlib, pathlib, tempfile
from collections import Counter
import eie_foundation_v0_6_stage25_fix9_core as old
import eie_foundation_v0_6_stage26_fix9_parts as new

def build(m, replay=False, observer=True):
    e=m.Engine(replay=replay)
    if not observer:e._observe_rays=lambda:None
    for c in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable'):e.event(c,[])
    return e

def ok(s):print('PASS',s,flush=True)
def frontier(e):return (e.ordered_units,e.ordered_turn,e.ordered_spine,e.ordered_stage,e.ordered_lane)
def structural(e):return [new.structural_record(r) for r in e.records]
def frag_kind(e,w):
    return e._existing(e._existing(w)['data']['core_occurrence'])['data']['kind']
def measures(e):
    fragment_witnesses=[r for r in e.archives['core_witnesses'] if frag_kind(e,r['gid']).startswith('fragment:')]
    fw={r['gid'] for r in fragment_witnesses}
    apps=[r for r in e.archives['shape_applications'] if r['data']['relation_witness'] in fw]
    pa=[r for r in e.archives['shape_applications'] if r['data']['relation_witness'] in e.part_witnesses]
    return {'records':len(e.records),'paths':len(e.paths),'cycles':len(e.archives['cycles']),**{k:v for k,v in new.backlog_status(e).items() if k.startswith('core_')},'fragment_roles':sum(r['data']['kind'].startswith('fragment:') for r in e.archives['core_patterns']),'fragment_witnesses':len(fw),'fragment_applications':len(apps),'fragment_applications_by_kind':dict(Counter(frag_kind(e,r['data']['relation_witness']) for r in apps)),'split_kinds':dict(Counter(r['data']['kind'] for r in e.archives['core_splits'])),'split_merge_applications':dict(Counter(e._existing(r['data']['relation_witness'])['family'] for r in pa)),'relations':dict(Counter(r['data']['kind'] for r in e.archives['relations']))}

p=pathlib.Path(old.__file__);before=hashlib.sha256(p.read_bytes()).hexdigest()
a=build(old,True);b=build(new)
for e in (a,b):e.event('ordered',[128])
assert a.states==b.states and frontier(a)==frontier(b)
assert [r['data']['expanded_recipe'] for r in a.archives['cycles']]==[r['data']['expanded_recipe'] for r in b.archives['cycles']]
assert all(r['data']['command'] in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable','ordered') for r in b.archives['events'])
ok('128 ordinary ticks, unchanged master states and cycle recipes; no manual targets')
print('RESULT',json.dumps(measures(b)),flush=True)
for r in b.archives['core_splits']:
    d=r['data'];o=b._existing(d['core_whole']);c=b._existing(d['core_capacity']);parts=d['core_parts'];event=b._existing(o['data']['core_events'][0]);kind=o['data']['kind']
    assert c['family']=='shape_splits' and c['data']['shape_slots']==d['shape_slots'] and len(parts)==len(d['shape_slots'])
    assert all(q<o['gid']<r['gid'] for q in parts)
    if kind=='association-return-release':assert parts==o['data']['core_events'] and [b._existing(q)['family'] for q in parts]==['zero_bindings','zero_returns','zero_releases']
    elif event['family']=='work_allowances':assert parts==event['data']['allowance_action_executions']
    elif event['family']=='expression_cycles':assert parts==event['data']['expression_visits']
    else:raise AssertionError('Unverified multi-event source')
    assert b.part_witnesses[r['gid']]==(b.roles['split'],[o['gid']],parts)
    m=b.keys['core_merges',r['key']];assert b.part_witnesses[m]==(b.roles['merge'],parts,[o['gid']])
    assert all(q in b.address_source for q in [r['gid'],m,*parts])
    for slot,part in zip(d['shape_slots'],parts):
        assert any(x['data'].get('core_split')==r['gid'] and x['data']['slot_record']==slot and x['data']['source_record']==part for x in b.archives['zero_returns'])
ok('Split parts are ordered original events; earned slots, exact inverse merge and per-part returns verified')
primitive_roles={}
for r in b.archives['core_witnesses']:
    d=r['data'];o=b._existing(d['core_occurrence'])['data']
    if o['kind']!='fragment:primitive-transition':continue
    ev=b._existing(d['core_outputs'][0]);parent,path=map(b._existing,d['core_inputs'])
    assert ev['family']=='primitives' and path['data']['execution']==ev['gid'] and path['data']['parent']==parent['gid']
    assert ev['data']['before']==parent['data']['state'] and ev['data']['after']==path['data']['state']
    primitive_roles.setdefault(d['core_role'],set()).add(ev['data']['action'])
assert any(v=={'S','I'} for v in primitive_roles.values())
print('SHARED_ACTION_ROLES', {k:sorted(v) for k,v in primitive_roles.items()},flush=True)
ok('Same learned structural role indexes both S and I transition witnesses without equating outcomes')
for r in b.archives['shape_applications']:
    d=r['data'];w=d['relation_witness']
    if w in b.part_witnesses:
        assert b.part_witnesses[w]==(d['applied_role'],d['application_inputs'],d['application_outputs'])
        print('PART_APPLICATION',json.dumps({'application':r['gid'],'witness':w,'family':b._existing(w)['family'],'inputs':d['application_inputs'],'outputs':d['application_outputs']}),flush=True)
assert any(r['data']['relation_witness'] in b.part_witnesses for r in b.archives['shape_applications'])
ok('Autonomous splitter/merger expression reuse with independently recorded witnesses')
assert new.replay(b.records).records==structural(b)
ok('Full deterministic replay of stamped autonomous archive')
c=build(new,True,False);c.event('ordered',[64]);assert c.archives['core_splits'] and c.archives['core_fragments']
print('OBSERVER_DISABLED_64',json.dumps(measures(c)),flush=True)
assert not any(r['data']['kind'] in ('addition','repeat','group','difference') for r in c.archives['relations'])
ok('Operational parts survive observer removal; mathematical observer still not replaced')
s=build(new);s.event('ordered',[48]);f=frontier(s);paths=dict(s.paths);s.event('catchup',[2]);assert f==frontier(s) and paths==s.paths
ok('Manual catch-up preserves frontier and paths')
with tempfile.TemporaryDirectory() as td:
    path=str(pathlib.Path(td)/'archive.json');new.save(s,path);t=new.load(path);assert t.records==s.records
    r=s.archives['core_splits'][0];g=r['gid']
    for k in ('characters','discoveries'):
        db=new.witness_db(path,k);row=db.execute('SELECT payload FROM witness WHERE gid=?',(g,)).fetchone();assert json.loads(row[0])==r
        owner=s.master_identity if k=='characters' else g
        assert db.execute('SELECT 1 FROM imprint WHERE owner=? AND event=?',(owner,g)).fetchone();db.close()
    sheet=new.historical_sheet(t,path,t.master_identity,True);assert any(x['identity']['gid']==g for x in sheet['core_parts_history'])
    s.event('ordered',[8]);t.event('ordered',[8]);assert structural(s)==structural(t)
    ok('Bounded physical save/load, stamps, master history, reciprocal imprints and continuation')
assert hashlib.sha256(p.read_bytes()).hexdigest()==before
ok('Stage 25 unchanged')
print('LIMITS: Supplied adapters expose recorded event boundaries, not arbitrary Python source fragments. Split/merge recall existing observations. Component roles use existing typed recognition and exact witness recall, not unseen-input execution. Shared primitive structure does not equate I and S. Single-event operations remain opaque below recorded granularity. First split/merge per activity seeds role work; later instances indexed. No new scheduling lane; fresh archive required. Observer replacement outstanding.',flush=True)
