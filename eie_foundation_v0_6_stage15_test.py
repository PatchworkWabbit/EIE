#!/usr/bin/env python3
"""Stage 15: earned-counter notation and provisional repeat pattern regression."""
import hashlib, json, pathlib, tempfile
import eie_foundation_v0_6_stage15 as m
import eie_foundation_v0_6_stage14 as old

def ok(s):print('PASS',s,flush=True)
def build(mod):
    e=mod.Engine()
    for c in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable'):e.event(c,[])
    return e
def structural(e):return [m.structural_record(r) for r in e.records]
def frontier(e):return e.ordered_units,e.ordered_turn,e.ordered_spine,e.ordered_stage,e.ordered_lane
p=pathlib.Path(old.__file__);sha=hashlib.sha256(p.read_bytes()).hexdigest()
e=build(m);e.event('ordered',[128]);base=build(old);base.event('ordered',[128]);assert frontier(e)==frontier(base) and e.states==base.states
ok('original primitive pathways and master progression unchanged at 128 ticks')
turn=[r['data'] for r in e.archives['compressions'] if r['data']['expanded_recipe']=='II']
assert turn[0]['notation']=='II' and turn[0]['tokens'][0]['counter'] is None
assert any(t['notation']=='C#'+str(e.counters['11'])+':I' for t in turn)
for r in e.archives['compressions']:
    for t in r['data']['tokens']:
        if t['counter'] is not None:
            assert e._existing(t['counter'])['data']['units']==t['units']
            assert t['notation']=='C#'+str(t['counter'])+':'+t['action']
        else:assert t['notation']==t['expanded']
ok('literal turn notation before earned counter; counter-reference notation afterward')
print('NOTATION',json.dumps(turn),flush=True)
assert not e.archives['pattern_candidates'];print('AUTONOMOUS_BEFORE_MANUAL_PROBE',json.dumps({'ticks':128,'records':len(e.records),'paths':len(e.paths),'repeat_witnesses':sum(r['data']['kind']=='repeat' for r in e.archives['relations']),'provisional_candidates':0}),flush=True)
role=e.roles['multiply'];a,b=e.paths['SSSS'],e.paths['SS'];key=m.canonical([role,[a,b]])
assert key not in e.shape_known and 'SSSSSSSS' not in e.paths
before=dict(e.paths);f=frontier(e);e.event('role-apply',[role,a,b]);assert before==e.paths and f==frontier(e)
r=e.archives['pattern_candidates'][-1];g=r['gid'];d=r['data']
assert d['candidate_recipe']=='SSSSSSSS' and d['candidate_components']==[a,a] and d['candidate_counter']==e.counters['11']
assert g in e.address_source and g not in e.candidate_confirmed and key not in e.shape_known
assert any(v['data']['source_record']==g for v in e.archives['zero_returns'])
assert all(x['data'].get('application_inputs')!=[a,b] for x in e.archives['role_applications'])
print('PROVISIONAL',json.dumps({'id':g,**d}),flush=True)
ok('manual pattern probe returned provisional eight-S recipe through Z0; no master path or verified product created')
# A provisional record can occupy an ordinary ZN association, without becoming a path.
e.event('zero-open',['*']);slot=e.archives['zn'][-1]['gid'];e.event('zero-bind',[slot,g]);assert e._existing(e.zero_active[slot])['data']['source_record']==g;e.event('zero-release',[slot]);assert e.paths==before
ok('provisional pattern is a reusable ZN association, not a verified numeric placement')
e.event('catchup',[8]);assert e.paths==before and f==frontier(e) and g not in e.candidate_confirmed
ok('manual catch-up does not force the candidate path or falsely confirm it')
with tempfile.TemporaryDirectory() as td:
    path=str(pathlib.Path(td)/'archive.json');m.save(e,path);loaded=m.load(path)
    assert loaded.records==e.records and loaded.candidate_by_inputs==e.candidate_by_inputs and g not in loaded.candidate_confirmed
    for family in ('characters','discoveries'):
        db=m.witness_db(path,family);row=db.execute('SELECT payload FROM witness WHERE gid=?',(g,)).fetchone();assert json.loads(row[0])==e._existing(g);db.close()
    ok('unresolved pattern and reciprocal timestamp witnesses survive save/load')
    loaded.event('ordered',[128]);e.event('ordered',[128]);assert structural(loaded)==structural(e)
    assert g in e.candidate_confirmed and 'SSSSSSSS' in e.paths
    conf=next(x for x in e.archives['pattern_confirmations'] if x['data']['candidate_record']==g)
    assert e._existing(conf['data']['candidate_relation'])['data']['factor_paths']==[a,b]
    assert conf['data']['candidate_path']==e.paths['SSSSSSSS']
    assert e._existing(g)['data']['status']=='provisional'
    assert any(x['data'].get('application_inputs')==[a,b] for x in e.archives['role_applications'])
    print('CONFIRMATION',json.dumps({'id':conf['gid'],**conf['data']}),flush=True)
    ok('ordinary master exploration independently confirms candidate; original provisional record preserved; exact application unlocked')
    assert m.replay(e.records).records==structural(e)
    ok('full deterministic replay including candidate and confirmation')
    assert m.replay(loaded.records).records==structural(loaded)
    ok('save/load continuation matches uninterrupted run')
# Unsupported mixed path does not silently receive a manufactured product.
if 'SIS' in e.paths:
    mixed=e.paths['SIS'];n=len(e.archives['pattern_candidates']);e.event('role-apply',[role,mixed,mixed]);assert len(e.archives['pattern_candidates'])==n
    ok('mixed-coordinate product remains unresolved; no supplied distribution')
assert hashlib.sha256(p.read_bytes()).hexdigest()==sha;ok('Stage 14 source unchanged')
print('FINAL',json.dumps({'records':len(e.records),'paths':len(e.paths),'master_cycles':len(e.archives['cycles']),'pattern_candidates':len(e.archives['pattern_candidates']),'confirmed':len(e.candidate_confirmed)}),flush=True)
