#!/usr/bin/env python3
"""Fix 8 independent route evidence, autonomous reuse, replay, persistence."""
import hashlib,json,pathlib,tempfile
import eie_foundation_v0_6_stage22_fix7_earned as old
import eie_foundation_v0_6_stage23_fix8 as new

def build(m):
    e=m.Engine()
    for c in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable'):e.event(c,[])
    return e

def frontier(e):return e.ordered_units,e.ordered_turn,e.ordered_spine,e.ordered_stage,e.ordered_lane

def structural(e):return [new.structural_record(r) for r in e.records]

def ok(s):print('PASS',s,flush=True)

def ancestry(e,g):
    ids=[];r=e._existing(g)
    while r['data']['parent'] is not None:
        d=r['data'];p=e._existing(d['parent']);x=e._existing(d['execution'])
        assert x['family']=='primitives' and x['data']['action']==d['action']
        assert x['data']['before']==p['data']['state'] and x['data']['after']==d['state']
        assert p['data']['recipe']+d['action']==d['recipe']
        ids.append(x['gid']);r=p
    assert r['gid']==e.paths[''];return list(reversed(ids))

p=pathlib.Path(old.__file__);h=hashlib.sha256(p.read_bytes()).hexdigest()
a=build(old);b=build(new)
assert not b.archives['route_comparisons'] and not b.archives['route_reuses']
for e in (a,b):e.event('ordered',[256])
assert frontier(a)==frontier(b) and a.states==b.states
assert [r['data']['expanded_recipe'] for r in a.archives['cycles']]==[r['data']['expanded_recipe'] for r in b.archives['cycles']]
assert all(r['data']['command'] in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable','ordered') for r in b.archives['events'])
ok('Autonomous target-free 256-tick workload; identical frontier, cycles and primitive states')
for r in b.archives['route_comparisons']:
    d=r['data'];long,short=d['route_long'],d['route_short'];x,y=b._existing(long),b._existing(short)
    w=b._existing(d['route_feedback']);wd=w['data']
    assert w['family']=='feedback' and wd['kind']=='return'
    assert (wd['path']==long and short in wd['equivalent_paths']) or (wd['path']==short and long in wd['equivalent_paths'])
    assert x['data']['state']==y['data']['state']==d['state']==wd['state']
    la,sa=ancestry(b,long),ancestry(b,short)
    assert la==d['route_long_actions'] and sa==d['route_short_actions']
    assert len(la)>len(sa) and la[len(sa):]==d['route_unmatched_actions']
    assert max([long,short,w['gid'],*la,*sa])<r['gid']
    assert {long,short,w['gid'],*la,*sa}<=new.references(r)
    assert r['gid'] in b.address_source
ok('All comparisons validated: exact oriented state, full primitive ancestry, strictly fewer transitions, Z0 availability')
assert b.archives['route_comparisons'] and b.archives['route_reuses']
queue_slots={c['slot'] for c in b.expression_queue};reused_slots=set();new_slots=set()
for r in b.archives['route_reuses']:
    d=r['data'];proof=b._existing(d['route_comparison'])['data'];origin=b._existing(d['route_original_context'])['data'];dest=b._existing(d['route_context'])['data'];slot=d['pattern_context']
    assert origin['pattern_anchor']==proof['route_long']==d['route_long']
    assert dest['pattern_anchor']==proof['route_short']==d['route_short']
    assert origin['pattern_source']==dest['pattern_source']==d['route_pattern']
    assert dest['pattern_context']==slot and origin['pattern_context'] in queue_slots and slot in queue_slots
    bind=b._existing(d['route_binding']);ret=b._existing(b.keys['zero_returns',str(bind['gid'])])
    assert bind['family']=='zero_bindings' and bind['data']['source_record']==d['route_comparison'] and bind['data']['slot_record']==slot
    assert ret['data']['returned_paths']==[d['route_short']] and ret['data']['source_record']==d['route_comparison']
    assert r['gid'] in b.address_source
    reused_slots.add(slot)
    if 'route_comparison' in dest:new_slots.add(slot)
visits=[r for r in b.archives['expression_visits'] if r['data']['expression_context'] in new_slots]
assert new_slots and visits
for r in visits:
    d=r['data'];assert b._existing(d['path'])['data']['recipe']==d['expanded_recipe']
    assert b._existing(d['expression_context'])['data']['expression_anchor']==d['expression_anchor']
ok('Actual route associations, Z0 returns, descendant visits; original contexts remain scheduled')
example=next(r for r in b.archives['route_reuses'] if b._existing(r['data']['route_long'])['data']['recipe']=='IIIIS' and b._existing(r['data']['route_short'])['data']['recipe']=='S')
print('EXAMPLE',json.dumps(example['data']|{'reuse_id':example['gid']}),flush=True)
print('METRICS',json.dumps({'old_records':len(a.records),'new_records':len(b.records),'paths':len(b.paths),'cycles':len(b.archives['cycles']),'comparisons':len(b.archives['route_comparisons']),'reuses':len(b.archives['route_reuses']),'recipient_contexts':len(reused_slots),'new_alternative_contexts':len(new_slots),'new_alternative_visits':len(visits),'pending_feedback':len(b.archives['feedback'])-b.route_feedback_cursor,'pending_contexts':len(b.archives['pattern_contexts'])-b.route_context_cursor}),flush=True)
assert new.replay(b.records).records==structural(b)
ok('Full deterministic replay and archive integrity')
c=build(new);c.event('ordered',[64]);assert c.archives['route_reuses']
f=frontier(c);paths=dict(c.paths);c.event('catchup',[4]);assert frontier(c)==f and paths==c.paths
ok('Manual catchup preserves master frontier and all primitive paths')
with tempfile.TemporaryDirectory() as td:
    path=str(pathlib.Path(td)/'archive.json');new.save(c,path);d=new.load(path);assert c.records==d.records
    r=c.archives['route_reuses'][0];g=r['gid'];slot=r['data']['pattern_context']
    for kind in ('characters','discoveries'):
        db=new.witness_db(path,kind);row=db.execute('SELECT payload FROM witness WHERE gid=?',(g,)).fetchone();assert json.loads(row[0])==r
        owner=slot if kind=='characters' else g
        assert db.execute('SELECT 1 FROM imprint WHERE owner=? AND event=?',(owner,g)).fetchone();db.close()
    sheet=new.historical_sheet(d,path,slot,True);assert any(x['identity']['gid']==g for x in sheet['route_learning_history'])
    c.event('ordered',[16]);d.event('ordered',[16]);assert structural(c)==structural(d)
    ok('Bounded physical save/load, original timestamps, reciprocal imprints, character sheet, deterministic resume')
assert hashlib.sha256(p.read_bytes()).hexdigest()==h
ok('Original Stage 22 source unchanged')
print('LIMITS: local rooted path comparison only. Host supplies comparison/association wiring, not path or result. Fewer transitions is not measured speedup. Master order unchanged; no original branches pruned. No general scheduler optimiser, arbitrary transformation equivalence, or autonomous role-hypothesis confirmation established. Physical persistence bounded; fresh archive required.',flush=True)
