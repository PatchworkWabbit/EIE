#!/usr/bin/env python3
"""Fix 6 independent regression: no new primitive paths from hypotheses."""
import hashlib,json,pathlib,tempfile
import eie_foundation_v0_6_stage20_fix5 as old
import eie_foundation_v0_6_stage21_fix6 as new

def build(m):
    e=m.Engine()
    for c in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable'):e.event(c,[])
    return e

def frontier(e):return e.ordered_units,e.ordered_turn,e.ordered_spine,e.ordered_stage,e.ordered_lane

def structural(e):return [new.structural_record(r) for r in e.records]
def ok(s):print('PASS',s,flush=True)

def validate(e):
    paths=set(e.paths.values());depth={};count=0
    returns={r['data']['source_record'] for r in e.archives['zero_returns'] if not r['data']['returned_paths']}
    for r in e.archives['pattern_candidates']:
        d=r['data'];g=r['gid'];deps=d.get('provisional_dependencies',[])
        assert g not in paths and g in e.address_source and g in returns
        recipe=''.join(e._existing(q)['data']['recipe' if e._existing(q)['family']=='paths' else 'candidate_recipe'] for q in d['candidate_inputs'])
        assert recipe==d['candidate_recipe'];assert all(q<g for q in deps)
        depth[g]=1+max((depth[q] for q in deps),default=0)
        if g in e.candidate_confirmed:
            c=e.provisional_confirmations[g];cd=e._existing(c)['data'];p=cd['candidate_path']
            assert e.paths[recipe]==p and p<c and g<c
            assert cd['provisional_parent_confirmations']==[e.provisional_confirmations[q] for q in deps]
            assert all(q<c for q in cd['provisional_parent_confirmations'])
            assert e._eq_path(g)==(p,[g,c])
        else:assert e._eq_path(g) is None
    for r in e.archives['provisional_expressions']:
        g=r['gid'];d=r['data'];deps=d['provisional_dependencies'];assert g not in paths and g in e.address_source and g in returns
        assert e._eq_path(g) is None and all(q<g for q in deps)
        assert all(q in d['provisional_inputs'] for q in deps)
        depth[g]=1+max(depth.get(q,1) for q in deps)
    for r in e.archives['provisional_resolutions']:
        g=r['gid'];d=r['data'];assert g not in paths and d['path'] in paths
        witness=e._existing(d['provisional_witness']);assert witness['family']=='nested_reuses' and witness['data']['nested_after']==[d['path']]
        assert all(q<g for q in d['provisional_parent_confirmations'])
        assert e._eq_path(g)[0]==d['path'];assert g in e.provisional_results[d['provisional_expression']]
    assert not any(g in paths for g in depth)
    assert all(e._existing(w)['family']=='relations' for w in e.shape_by_witness)
    return {'records':len(e.records),'paths':len(paths),'cycles':len(e.archives['cycles']),'literal_candidates':len(e.archives['pattern_candidates']),'chained_literals':sum(bool(r['data'].get('provisional_dependencies')) for r in e.archives['pattern_candidates']),'confirmed_literals':len(e.candidate_confirmed),'role_hypotheses':len(e.archives['provisional_expressions']),'role_resolutions':len(e.archives['provisional_resolutions']),'max_literal_depth':max((depth[r['gid']] for r in e.archives['pattern_candidates']),default=0),'pending_continuations':len(e.provisional_continuations)}

p=pathlib.Path(old.__file__);h=hashlib.sha256(p.read_bytes()).hexdigest()
a=build(old);b=build(new)
for t in (256,512,768,1024):
    a.event('ordered',[256]);b.event('ordered',[256]);assert frontier(a)==frontier(b) and a.states==b.states
    data=validate(b);print('AUTONOMOUS',t,json.dumps(data),flush=True)
assert data['chained_literals'] and data['role_hypotheses'] and data['confirmed_literals']
assert all(r['data']['command'] in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable','ordered') for r in b.archives['events'])
ok('Autonomous provisional chains and role hypotheses; original S/I map and master progression unchanged')
for r in b.archives['pattern_candidates']:
    if r['data'].get('provisional_dependencies'):
        print('FIRST_CHAIN',json.dumps({'id':r['gid'],'recipe':r['data']['candidate_recipe'],'parents':r['data']['provisional_dependencies'],'confirmed':r['gid'] in b.candidate_confirmed}),flush=True);break
assert new.replay(b.records).records==structural(b)
ok('Full autonomous archive deterministic structural replay and integrity')
# Separate manually prompted integration test. No expected numerical result is
# passed to the engine; choose an existing add witness with matching orientation.
c=build(new);c.event('ordered',[64]);first=c.archives['pattern_candidates'][0];g=first['gid'];assert g not in c.candidate_confirmed
assert first['data']['candidate_recipe']=='IIIIIII'
shape=next(r for r in c.archives['shape_splits'] if len(r['data']['shape_slots'])==3);slots=shape['data']['shape_slots']
anchor=c.paths['III'];w,role,ins,outputs=next((w,role,ins,out) for w,(role,ins,out) in c.shape_by_witness.items() if anchor in ins and len(ins)==2 and c._existing(role)['data']['name']=='add')
config=[role,*[g if q==anchor else q for q in ins]]
for slot,source in zip(slots,config):c.event('zero-bind',[slot,source])
c.event('shape-evaluate',[shape['gid']]);r=c.archives['provisional_expressions'][-1];r1=r['gid'];assert r['data']['provisional_inputs']==config
for slot in slots:c.event('zero-release',[slot])
assert not c.provisional_results.get(r1) and c._eq_path(g) is None
before=dict(c.paths);f=frontier(c);c.event('catchup',[4]);assert before==c.paths and frontier(c)==f and not c.provisional_results.get(r1)
ok('Manual catch-up preserves frontier and does not promote unconfirmed operands')
# Save while dependency is pending, verify timestamp and exact continuation.
with tempfile.TemporaryDirectory() as td:
    path=str(pathlib.Path(td)/'archive.json');new.save(c,path);d=new.load(path)
    assert c.records==d.records and c.provisional_ready==d.provisional_ready and c.provisional_continuations==d.provisional_continuations and c.provisional_children==d.provisional_children
    for kind in ('characters','discoveries'):
        db=new.witness_db(path,kind);row=db.execute('SELECT payload FROM witness WHERE gid=?',(r1,)).fetchone();assert json.loads(row[0])==r
        owner=r['data']['provisional_context'] if kind=='characters' else r1
        assert db.execute('SELECT 1 FROM imprint WHERE owner=? AND event=?',(owner,r1)).fetchone();db.close()
    sheet=new.historical_sheet(d,path,r['data']['provisional_context'],True);assert any(x['identity']['gid']==r1 for x in sheet['provisional_dependency_history'])
    c.event('ordered',[64]);d.event('ordered',[64]);assert structural(c)==structural(d)
    ok('Bounded save/load while unresolved, reciprocal timestamp imprints, character sheet, pending continuations, identical resume')
for i in range(4):
    c.event('ordered',[256]);validate(c)
    if c.provisional_results.get(r1):break
assert c.provisional_results.get(r1), 'manual role probe failed to resolve'
res=c._existing(c.provisional_results[r1][0]);assert res['data']['path']==outputs[0];assert c.provisional_confirmations[g] in res['data']['provisional_parent_confirmations']
print('MANUAL_ROLE_PROBE',json.dumps({'candidate':g,'confirmation':c.provisional_confirmations[g],'expression':r1,'resolution':res['gid'],'original_witness':w,'result_path':res['data']['path'],'result_recipe':c._existing(res['data']['path'])['data']['recipe']}),flush=True)
ok('Pending role expression resumed and resolved using original independent witness only after confirmation')
assert hashlib.sha256(p.read_bytes()).hexdigest()==h
ok('Stage 20 source preserved')
print('LIMITS: provisional literal candidates and symbolic role expressions; only independently observed literal paths and witnessed role reductions confirm. No general arithmetic law or arbitrary role execution. One pending continuation plus one pending dependency resume per existing composition pass; this is supplied work allocation, not learned optimisation. Physical persistence tested on bounded archive. Fresh archive required.',flush=True)
