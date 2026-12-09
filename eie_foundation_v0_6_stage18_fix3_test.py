#!/usr/bin/env python3
"""Fix 3 regression; Stage 17 required for comparison only."""
import hashlib,json,pathlib,tempfile
from collections import Counter
import eie_foundation_v0_6_stage17_fix2 as old
import eie_foundation_v0_6_stage18_fix3 as new

def build(m):
    e=m.Engine()
    for c in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable'):e.event(c,[])
    return e

def frontier(e):return e.ordered_units,e.ordered_turn,e.ordered_spine,e.ordered_stage,e.ordered_lane

def structural(e):return [new.structural_record(r) for r in e.records]
def ok(s):print('PASS',s,flush=True)
def names(e,rows):return dict(Counter(e._existing(r['data']['applied_role'])['data']['name'] for r in rows))
def verify(e):
    for g,t in e.role_seeded.items():
        r=e._existing(g);trial=e._existing(t);d=r['data'];td=trial['data']
        role,inputs,outputs=e.shape_by_witness[d['relation_witness']]
        assert r['family']=='role_applications' and trial['family']=='shape_trials'
        assert [role,*inputs]==td['shape_sources'] and d['application_outputs']==outputs
        shape=e._existing(td['shape_record']);assert shape['family']=='shape_splits' and shape['gid']<t
        assert shape['data']['shape_slots']==td['shape_slots']
        assert len(td['shape_slots'])==len(td['shape_sources'])==len(td['binding_records'])
        for slot,source,binding in zip(td['shape_slots'],td['shape_sources'],td['binding_records']):
            z=e._existing(binding)['data'];assert z['slot_record']==slot and z['source_record']==source and binding<t
        assert td.get('role_seed_application',g)==g and td.get('role_seed_witness',d['relation_witness'])==d['relation_witness']
    returned={(r['data']['slot_record'],r['data']['source_record']) for r in e.archives['zero_returns']}
    for r in e.archives['shape_applications']:
        d=r['data'];w=d['relation_witness'];role,inputs,outputs=e.shape_by_witness[w]
        assert w<r['gid'] and e._existing(w)['family']=='relations'
        assert (role,inputs,outputs)==(d['applied_role'],d['application_inputs'],d['application_outputs'])
        assert d['shape_application']<r['gid']
        assert all((d['output_context'],p) in returned for p in outputs)
    for r in e.archives['pattern_confirmations']:
        d=r['data'];c=e._existing(d['candidate_record']);p=e._existing(d['candidate_path'])
        assert c['gid']<p['gid']<r['gid'] and c['data']['candidate_recipe']==p['data']['recipe']

p=pathlib.Path(old.__file__);h=hashlib.sha256(p.read_bytes()).hexdigest()
a,b=build(old),build(new)
for tick in (256,512,768,1024):
    a.event('ordered',[256]);b.event('ordered',[256]);assert frontier(a)==frontier(b) and a.states==b.states
    verify(b)
    print('AUTONOMOUS',json.dumps({'ticks':tick,'paths':len(b.paths),'cycles':len(b.archives['cycles']),'records':len(b.records),'baseline_expression_applications':len(a.archives['shape_applications']),'expression_applications':len(b.archives['shape_applications']),'roles':names(b,b.archives['shape_applications']),'seeds':len(b.role_seeded),'pending_seeds':len(b.role_seed_pending),'nested_queue':len(b.nested_queue),'literal_candidates':len(b.archives['pattern_candidates']),'literal_confirmed':len(b.candidate_confirmed)}),flush=True)
assert not a.archives['shape_applications'] and b.archives['shape_applications']
assert set(names(b,b.archives['shape_applications']))==set(b._existing(v[0])['data']['name'] for v in b.shape_by_witness.values())
assert all(r['data']['command'] in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable','ordered') for r in b.archives['events'])
assert b.archives['pattern_candidates'] and b.candidate_confirmed
ok('All five indexed exact relation roles reached autonomous expression reuse; no manual mathematical prompts; provisional literal joins remain active')
ok('Complete primitive state map and master frontier identical at every checkpoint')
seeds=set(b.role_seeded.values())
queued=sum(task[1] in seeds for q in b.walk_expanders.values() for task in q)
ready=sum(task[1] in seeds for q in b.shape_frontiers.values() for task in q)
advanced=sum(r['data'].get('parent_trial') in seeds for r in b.archives['shape_trials'])
assert queued or ready or advanced
print('ROLE_DESCENDANTS',json.dumps({'queued_expanders':queued,'ready_configs':ready,'executed_successor_trials':advanced}),flush=True)
ok('Role-bearing configurations feed existing witnessed relationship queues; execution of their successors not guaranteed within workload')
assert not hasattr(new.Engine,'_propose_repeat') and not hasattr(new.Engine,'_ray_parts')
ok('No restored multiplication-specific substitution helper')
for r in b.archives['shape_applications']:
    d=r['data']
    if d['applied_role']==b.roles['multiply'] and [b._existing(g)['data']['recipe'] for g in d['application_inputs']]==['SS','SS']:
        print('EXAMPLE',json.dumps({'application':r['gid'],'trial':d['shape_application'],'witness':d['relation_witness'],'inputs':['SS','SS'],'outputs':[b._existing(g)['data']['recipe'] for g in d['application_outputs']]}),flush=True);break
else:print('No 2x2 example in bounded run; other exact multiplication applications verified',flush=True)
assert new.replay(b.records).records==structural(b)
ok('Full 1024-tick deterministic structural replay, fingerprints and clocks')
c=build(new);c.event('ordered',[96]);before=dict(c.paths);f=frontier(c)
c.event('catchup',[8]);assert c.paths==before and frontier(c)==f;verify(c)
ok('Manual catch-up preserves primitive frontier')
with tempfile.TemporaryDirectory() as td:
    path=str(pathlib.Path(td)/'archive.json');new.save(c,path);d=new.load(path)
    assert d.records==c.records and d.role_seeded==c.role_seeded and d.role_seed_pending==c.role_seed_pending and d.nested_queue==c.nested_queue and d.walk_expanders==c.walk_expanders
    trial=next(r for r in c.archives['shape_trials'] if 'role_seed_application' in r['data'])
    for family in ('characters','discoveries'):
        db=new.witness_db(path,family);row=db.execute('SELECT payload FROM witness WHERE gid=?',(trial['gid'],)).fetchone();assert json.loads(row[0])==trial;db.close()
    sheet=new.historical_sheet(d,path,trial['gid']);assert any(r['identity']['gid']==trial['gid'] for r in sheet['role_expression_history'])
    c.event('ordered',[64]);d.event('ordered',[64]);assert structural(c)==structural(d);verify(d)
    ok('Bounded save/load, pending traversal and role work, original timestamps, reciprocal witnesses, identical continuation')
assert hashlib.sha256(p.read_bytes()).hexdigest()==h
ok('Stage 17 source preserved')
print('LIMITS: Exact witnessed roles only. Wiring existing role work into previously earned expression capacity, not discovery of a new law. Shape selection prefers a matching result split or first free earned capacity; role-first tuple is association representation only. Existing role-work scan and budget remain. Fresh archive required. Full physical persistence tested on bounded archive only.',flush=True)
