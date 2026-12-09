#!/usr/bin/env python3
"""Fix 2: autonomous generic literal substitution, not a multiplication solver.
Requires preserved Stage 16 for comparison. Engine itself is standalone.
"""
import hashlib,json,pathlib,tempfile
import eie_foundation_v0_6_stage16_fix1 as old
import eie_foundation_v0_6_stage17_fix2 as new

def build(m):
    e=m.Engine()
    for c in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable'):e.event(c,[])
    return e

def frontier(e):return e.ordered_units,e.ordered_turn,e.ordered_spine,e.ordered_stage,e.ordered_lane

def structural(e):return [new.structural_record(r) for r in e.records]
def ok(s):print('PASS',s,flush=True)
def verify(e):
    for r in e.archives['pattern_candidates']:
        d=r['data'];g=r['gid'];s=e._existing(d['shape_record'])['data']
        assert d['original_components']==s['shape_components'] and d['candidate_components']!=s['shape_components']
        assert d['shape_slots']==s['shape_slots'] and d['pattern_template']==s['shape_witness']
        assert len(d['binding_records'])==len(s['shape_slots'])==len(d['candidate_inputs'])
        for slot,source,binding in zip(s['shape_slots'],d['candidate_inputs'],d['binding_records']):
            b=e._existing(binding)['data'];assert b['slot_record']==slot and b['source_record']==source and binding<g
        assert d['candidate_recipe']==''.join(e._existing(q)['data']['recipe'] for q in d['candidate_inputs'])
        assert d['status']=='provisional' and g in e.address_source
        assert 'applied_role' not in d and g not in e.paths.values()
        if d['candidate_recipe'] in e.paths:assert e.paths[d['candidate_recipe']]>g
        assert any(t['data']['source_record']==g and not t['data']['returned_paths'] for t in e.archives['zero_returns'])
    for r in e.archives['pattern_confirmations']:
        d=r['data'];c=e._existing(d['candidate_record']);p=e._existing(d['candidate_path']);w=e._existing(d['candidate_relation'])
        assert c['gid']<p['gid']<r['gid'] and w['family']=='shape_merges'
        assert c['data']['candidate_recipe']==p['data']['recipe']==w['data']['expanded_recipe']
        assert w['data']['shape_components']==c['data']['candidate_components']
        assert d['candidate_record'] in e.candidate_confirmed
        assert 'applied_role' not in d

p=pathlib.Path(old.__file__);h=hashlib.sha256(p.read_bytes()).hexdigest()
a,b=build(old),build(new)
assert not hasattr(new.Engine,'_propose_repeat') and not hasattr(new.Engine,'_ray_parts')
assert '_propose_repeat' not in pathlib.Path(new.__file__).read_text()
ok('Physical removal of multiplication-specific block substitution; no replacement role formula')
for tick in (256,512,768,1024):
    a.event('ordered',[256]);b.event('ordered',[256]);assert frontier(a)==frontier(b) and a.states==b.states
    verify(b)
    print('AUTONOMOUS',json.dumps({'ticks':tick,'paths':len(b.paths),'records':len(b.records),'cycles':len(b.archives['cycles']),'candidates':len(b.archives['pattern_candidates']),'confirmed':len(b.candidate_confirmed),'role_trials':sum(any(q and b._existing(q)['family']=='roles' for q in r['data'].get('shape_sources',[])) for r in b.archives['shape_trials'])}),flush=True)
assert b.archives['pattern_candidates'] and b.candidate_confirmed
assert all(r['data']['shape_application'] is not None for r in b.archives['pattern_candidates'])
ok('Autonomous changed-slot configurations preserve independent binding evidence, return provisional associations and confirm only independently reached literal paths')
for r in b.archives['pattern_candidates']:
    print('CANDIDATE',json.dumps({'gid':r['gid'],**r['data'],'confirmed':r['gid'] in b.candidate_confirmed}),flush=True)
for r in b.archives['pattern_confirmations']:print('CONFIRMATION',json.dumps({'gid':r['gid'],**r['data']}),flush=True)
ok('Full master progression and complete primitive state map unchanged at every checkpoint')
assert new.replay(b.records).records==structural(b)
ok('1024-tick deterministic structural replay')
# Explicit multiplication probe cannot trigger removed special recipe generator.
c=build(new);c.event('ordered',[128]);role=c.roles['multiply'];x,y=c.paths['SSSS'],c.paths['SS'];key=new.canonical([role,[x,y]])
assert key not in c.shape_known and 'SSSSSSSS' not in c.paths
before=dict(c.paths);count=len(c.archives['pattern_candidates']);f=frontier(c)
c.event('role-apply',[role,x,y]);assert c.paths==before and frontier(c)==f and len(c.archives['pattern_candidates'])==count and key in c.shape_role_pending
ok('Old manual multiplication probe remains unresolved; no supplied block replacement')
# Bounded persistence with unresolved literal candidates, and manual catch-up.
assert any(r['gid'] not in c.candidate_confirmed for r in c.archives['pattern_candidates'])
c.event('catchup',[8]);assert c.paths==before and frontier(c)==f
verify(c);ok('Manual catch-up preserves primitive frontier')
with tempfile.TemporaryDirectory() as td:
    path=str(pathlib.Path(td)/'archive.json');new.save(c,path);d=new.load(path)
    assert d.records==c.records and d.candidate_by_join==c.candidate_by_join and d.candidate_confirmed==c.candidate_confirmed
    assert d.shape_unseen_joins==c.shape_unseen_joins and d.walk_expanders==c.walk_expanders
    candidate=next(r for r in c.archives['pattern_candidates'] if r['gid'] not in c.candidate_confirmed)
    for family in ('characters','discoveries'):
        db=new.witness_db(path,family);row=db.execute('SELECT payload FROM witness WHERE gid=?',(candidate['gid'],)).fetchone();assert json.loads(row[0])==candidate;db.close()
    sheet=new.historical_sheet(d,path,candidate['gid']);assert any(r['identity']['gid']==candidate['gid'] for r in sheet['provisional_pattern_history'])
    c.event('ordered',[128]);d.event('ordered',[128]);assert structural(c)==structural(d);verify(d)
    ok('Bounded save/load with unresolved candidates, reciprocal timestamps and identical continuation')
assert hashlib.sha256(p.read_bytes()).hexdigest()==h
ok('Stage 16 source preserved')
print('LIMITS: Generic literal path substitution only; non-path role transformations and autonomous generalisation remain for later fixes. No multiplication inferred from a joined path. Stage 17 uses fresh archive; historical archives replay with original engine. No new search policy or quota.',flush=True)
