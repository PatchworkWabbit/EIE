#!/usr/bin/env python3
"""Verify early literal recognition, exact repeated-block reuse, and persistence."""
import hashlib, json, pathlib, tempfile
import eie_foundation_v0_6_stage14 as m
import eie_foundation_v0_6_stage13 as old

def ok(s): print('PASS',s,flush=True)
def build(mod):
    e=mod.Engine()
    for c in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable'):e.event(c,[])
    return e
def structure(e):return [m.structural_record(r) for r in e.records]
def frontier(e):return e.ordered_units,e.ordered_turn,e.ordered_spine,e.ordered_stage,e.ordered_lane
p=pathlib.Path(old.__file__);sha=hashlib.sha256(p.read_bytes()).hexdigest()
e=build(m)
assert e.roles['split']<e.roles['full_turn'] and e.roles['merge']<e.roles['full_turn']
assert all('S' not in p for p in e.paths)
s=e.archives['splitters'][0];j=e.archives['mergers'][0]
assert s['data']['groups']==['I','I'] and s['data']['expanded']=='II'
assert j['data']['symbols']=='II' and j['data']['splitter']==s['gid']
assert e.states['II']==('-0','','','','')
assert '00404' not in pathlib.Path(m.__file__).read_text()
ok('split and inverse merge earned from first two observed I actions, before S; no fixed template')
e.event('ordered',[256]);a=build(old);a.event('ordered',[256])
assert frontier(e)==frontier(a)
assert [r['data']['expanded_recipe'] for r in e.archives['cycles']]==[r['data']['expanded_recipe'] for r in a.archives['cycles']]
assert all(r['gid'] in e.address_source for f in ('counter','compressions','feedback','splitters','mergers','path_index','operators','plane','orientations') for r in e.archives[f])
ok('master progression unchanged; existing representation families available through Z0')
turn=next(r for r in e.archives['compressions'] if r['data']['expanded_recipe']=='II' and r['data']['tokens'][0].get('turn_witness'))
assert turn['data']['notation']=='2I' and turn['gid']<e.counters['11']
assert any(r['data']['expanded_recipe']=='II' and r['data']['tokens'][0]['counter']==e.counters['11'] for r in e.archives['compressions'])
assert e.states['IIIIS']==e.states['S']
assert any(r['data'].get('path')==e.paths['IIIIS'] and e.paths['S'] in r['data']['equivalent_paths'] for r in e.archives['feedback'])
ok('2I recorded before numeric counter 2; later linked to counter 2; IIIIS and S retain independent equivalent-state evidence')
reps=[r for r in e.archives['relations'] if r['data']['kind']=='repeat']
assert reps and all(r['gid'] in e.shape_by_witness for r in reps)
for r in reps:
    d=r['data']; role,ins,outs=e.shape_by_witness[r['gid']]
    assert role==e.roles['multiply'] and ins==d['factor_paths'] and outs==[d['result_path']]
    b,c=[e._existing(g)['data']['state'] for g in ins];v=e._existing(outs[0])['data']['state']
    assert v[0]==b[0] and all(len(t)==len(u)*len(c[1]) for t,u in zip(v[1:],b[1:])) # independent diagnostic only
apps=[r for r in e.archives['role_applications'] if e._existing(r['data']['relation_witness'])['data']['kind']=='repeat']
assert apps
print('AUTONOMOUS',json.dumps({'ticks':256,'records':len(e.records),'paths':len(e.paths),'cycles':len(e.archives['cycles']),'split_role':e.roles['split'],'merge_role':e.roles['merge'],'first_counter_2':e.counters['11'],'early_2I':turn['gid'],'available_associations':len(e.address_source)-1,'repeat_witnesses':len(reps),'indexed_repeat_witnesses':sum(r['gid'] in e.shape_by_witness for r in reps),'autonomous_repeat_applications':len(apps),'shape_splits':len(e.archives['shape_splits'])}),flush=True)
ok('all literal repeat witnesses indexed and independently checked; automatic exact multiplication reuse executed')
# Separate manual verification using existing 2 and 4 paths, not a discovery target.
q=e.paths['SS'];t=e.paths['SSSS'];before=dict(e.paths)
e.event('role-apply',[e.roles['multiply'],q,q]);assert e.paths==before
r=next(r for r in e.archives['role_applications'] if r['data']['application_inputs']==[q,q] and r['data']['applied_role']==e.roles['multiply'])
assert r['data']['application_outputs']==[t];print('MANUAL_2x2',json.dumps({'application':r['gid'],'witness':r['data']['relation_witness'],'inputs':[q,q],'output':t}),flush=True)
ok('manual exact 2 x 2 witness returns SSSS without generating paths')
assert m.replay(e.records).records==structure(e);ok('deterministic full replay')
w=build(m);w.event('ordered',[64]);b=(frontier(w),dict(w.paths));w.event('catchup',[8]);assert b==(frontier(w),dict(w.paths));ok('catch-up preserves primitive frontier')
with tempfile.TemporaryDirectory() as td:
    path=str(pathlib.Path(td)/'archive.json');m.save(w,path);r=m.load(path)
    assert r.records==w.records and r.address_source==w.address_source
    for kind in ('characters','discoveries'):
        db=m.witness_db(path,kind)
        raw=db.execute('SELECT payload FROM witness WHERE gid=?',(s['gid'],)).fetchone();assert json.loads(raw[0])==w._existing(s['gid'])
        db.close()
    r.event('ordered',[16]);w.event('ordered',[16]);assert structure(r)==structure(w)
    m.save(r,path);assert m.load(path).records==r.records
    ok('bounded save/load/resume and independent stamped witnesses')
assert hashlib.sha256(p.read_bytes()).hexdigest()==sha;ok('Stage 13 source unchanged')
print('DONE: exact repeated-block reuse only; no general distributivity, new shape primitive or pi supplied.',flush=True)
