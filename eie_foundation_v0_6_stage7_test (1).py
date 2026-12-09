#!/usr/bin/env python3
import pathlib,tempfile,hashlib,json
import eie_foundation_v0_6_stage7 as m
import eie_foundation_v0_6_stage6_strict as old

def ok(s):print('PASS',s,flush=True)
def base(cls):
 e=cls()
 for c in ('zero-enable','zn-enable','role-enable','expression-enable'):e.event(c,[])
 return e
def finish(e):
 for _ in range(1000):
  if e.role_active is None:return
  e.event('role-work',[1])
 raise AssertionError('unfinished application')
def bind(e,slot,source):e.event('zero-bind',[slot,source])
def release(e,slots):
 for q in slots:e.event('zero-release',[q])
def structural(e):return [m.structural_record(r) for r in e.records]
def replay_path(recipe):
 state=m.ROOT
 for c in recipe:state=m.I(state) if c=='I' else m.S(state)[0]
 return list(state)
a=base(m.Engine);a.event('shape-enable',[]);a.event('ordered',[128]);a.event('shape-work',[256]);a.event('expression-work',[128]);a.event('shape-work',[256]);a.event('role-work',[64]);a.event('shape-work',[256]);finish(a)
assert not any(r['data']['command'] in ('role-apply','shape-apply','shape-split','shape-join','want') for r in a.archives['events'])
assert a.archives['shape_splits'] and a.archives['shape_trials'] and a.archives['shape_applications'] and a.archives['shape_composites']
assert any(r['data']['shape_application'] for r in a.archives['shape_applications'])
for r in a.archives['shape_splits']:
 d=r['data'];p=a._existing(d['path'])['data'];assert ''.join(d['segments'])==p['recipe'];assert len(d['shape_slots'])==len(d['shape_components'])==len(d['segments']);assert len(set(d['shape_slots']))==len(d['shape_slots']);assert a._shape_spec(d['shape_witness']) is not None
for r in a.archives['shape_merges']:
 d=r['data'];p=a._existing(d['result_path'])['data'];assert replay_path(d['expanded_recipe'])==p['state'];assert d['expanded_recipe']==p['recipe']
 if d['kind']=='literal inverse of witnessed split':assert a._existing(d['shape_record'])['data']['path']==d['result_path']
assert any(r['data']['kind']=='root-framed ordered path join; supplied generic framing' for r in a.archives['shape_merges'])
assert any(r['data']['expression_context'] in a.shape_owner for r in a.archives['expression_visits'])
assert all(r['data']['mode']=='independent-product-witness' for r in a.archives['role_applications'] if r['data']['applied_role']==a.roles['multiply'])
assert a._product_witness([a.paths['SIS']]*2) is None
ok('autonomous shapes, inherited visits, slot applications, literal inverse and changed path joins, no mixed product shortcut')
print('AUTONOMOUS',json.dumps(m.role_status(a)),flush=True);print('AUTONOMOUS_RECORDS',len(a.records),flush=True)
print('SLOT_APPLICATIONS',json.dumps({k:sum(r['data']['kind']==k for r in a.archives['shape_applications']) for k in sorted({r['data']['kind'] for r in a.archives['shape_applications']})}),flush=True)
e=base(m.Engine);e.event('ordered',[128]);e.event('shape-enable',[]);finish(e)
w=next(r for r in e.archives['compressions'] if r['data']['expanded_recipe']=='IIIII' and e._shape_spec(r['gid']))
e.event('shape-split',[w['gid']]);shape=e.archives['shape_splits'][-1];d=shape['data'];slots=d['shape_slots'];assert len(slots)==5 and d['segments']==list('IIIII');assert len(set(slots))==5 and not set(slots)&e.zero_active.keys();assert e._existing(d['path'])['data']['state']==['i0','','','','']
e.event('shape-merge',[shape['gid']]);assert e.archives['shape_merges'][-1]['data']['result_path']==d['path']
ok('earned five-I expansion produces five independent slots and restores exact oriented-zero path')
bind(e,slots[0],e.roles['add']);bind(e,slots[1],e.paths['S']);bind(e,slots[2],e.paths['IS']);e.event('shape-apply',[shape['gid'],*slots[:3]]);finish(e)
r=e.archives['shape_applications'][-1]['data'];app=e._existing(r['shape_application'])['data'];result=e._existing(app['application_outputs'][0])['data'];assert m.coordinates(result['state'])==(1,1);assert not set(slots[3:])&e.zero_active.keys();release(e,slots[:3]);ok('roles and path operands occupy earned slots; unused slots stay blank; addition executes')
w2=next(r for r in e.archives['relations'] if r['data'].get('result_path')==e.paths['SIS'] and e._shape_spec(r['gid']) and e._shape_spec(r['gid'])[1]==[e.paths['S'],e.paths['IS']]);e.event('shape-split',[w2['gid']]);s2=e.archives['shape_splits'][-1];q=s2['data']['shape_slots'];assert s2['data']['segments']==['S','IS'];bind(e,q[0],e.paths['S']);bind(e,q[1],e.paths['S']);e.event('shape-join',[s2['gid']]);release(e,q)
for _ in range(30):
 e.event('shape-work',[8]);rs=[r for r in e.archives['shape_merges'] if r['data']['shape_record']==s2['gid'] and r['data']['shape_components']==[e.paths['S']]*2]
 if rs:break
assert rs and rs[-1]['data']['expanded_recipe']=='SS';ok('mixed path split and changed bindings produce a different verified merged path')
finish(e);bind(e,slots[0],e.roles['multiply']);bind(e,slots[1],e.paths['SIS']);bind(e,slots[2],e.paths['SIS']);e.event('shape-apply',[shape['gid'],*slots[:3]]);assert e.archives['shape_applications'][-1]['data']['kind']=='unresolved';release(e,slots[:3]);ok('mixed multiplication remains unresolved')
for _ in range(3):e.event('role-work',[32]);e.event('shape-work',[64]);finish(e)
c=next(r for r in e.archives['shape_composites'] if 0<len(r['data']['application_inputs'])<len(slots) and r['data']['application_outputs']);ins=c['data']['application_inputs'];bind(e,slots[0],c['gid'])
for q,p in zip(slots[1:],ins):bind(e,q,p)
e.event('shape-apply',[shape['gid'],*slots[:len(ins)+1]]);assert e.archives['shape_composite_reuses'][-1]['data']['application_outputs']==c['data']['application_outputs'];release(e,slots[:len(ins)+1]);ok('exact two-step composite occupies role slot and returns witnessed outputs')
with tempfile.TemporaryDirectory() as t:
 p=str(pathlib.Path(t)/'old.json');n=str(pathlib.Path(t)/'new.json');prev=base(old.Engine);prev.event('ordered',[64]);old.save(prev,p);digest=hashlib.sha256(open(p,'rb').read()).hexdigest();v=m.load(p);assert v.records==prev.records;v.event('shape-enable',[]);assert v.records[:len(prev.records)]==prev.records;assert hashlib.sha256(open(p,'rb').read()).hexdigest()==digest;ok('strict Stage 6 archive imports without rewriting historical prefix')
 m.save(e,n);b=m.load(n);assert b.records==e.records
 bind(e,slots[0],e.paths['S']);bind(b,slots[0],b.paths['S']);e.event('expression-work',[32]);b.event('expression-work',[32]);assert slots[0] in e.zero_active;release(e,[slots[0]]);release(b,[slots[0]])
 e.event('shape-work',[24]);b.event('shape-work',[24]);assert structural(e)==structural(b);ok('archive replay and deterministic continuation; active association not overwritten')
 for kind in ('characters','discoveries'):
  db=m.witness_db(n,kind);row=db.execute('SELECT payload FROM witness WHERE gid=?',(shape['gid'],)).fetchone();assert json.loads(row[0])==shape;db.close()
 sheet=m.historical_sheet(b,n,slots[0],True);assert any(r['interaction_id']==shape['gid'] for r in sheet['historical_imprints']);ok('both witness databases preserve split record and character timestamp imprint')
print('DONE all assertions passed',flush=True)
