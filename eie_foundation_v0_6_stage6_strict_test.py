#!/usr/bin/env python3
import tempfile,pathlib,hashlib,json
import eie_foundation_v0_6_stage6_strict as m
import eie_foundation_v0_6_stage5 as old

def ok(s):print('PASS',s,flush=True)
def base(cls):
 e=cls();e.event('zero-enable',[]);e.event('zn-enable',[]);e.event('ordered',[128]);e.event('role-enable',[]);return e
def finish(e):
 for _ in range(1000):
  if e.role_active is None:return
  e.event('role-work',[1])
 raise AssertionError('unfinished')
def structural(e):return [m.structural_record(r) for r in e.records]
with tempfile.TemporaryDirectory() as tmp:
 p=str(pathlib.Path(tmp)/'old.json');q=str(pathlib.Path(tmp)/'new.json')
 prev=base(old.Engine);old.save(prev,p);sha=hashlib.sha256(open(p,'rb').read()).hexdigest()
 e=m.load(p);assert e.records==prev.records;e.event('expression-enable',[]);assert e.records[:len(prev.records)]==prev.records
 ok('prior archive replays and historical prefix is unchanged')
 original=m.Stage5Engine._role_recipe
 def trap(self,name,inputs):
  if name=='multiply':raise AssertionError('supplied multiply interpreter called')
  return original(self,name,inputs)
 m.Stage5Engine._role_recipe=trap
 mixed=e.paths['SIS'];n=len(e.archives['role_applications']);e.event('role-apply',[e.roles['multiply'],mixed,mixed]);finish(e)
 assert len(e.archives['role_applications'])==n and e.expression_pending_products
 attempt=e.archives['role_attempts'][-1];out=attempt['data']['output_context'];e.event('expression-work',[20]);assert any(r['data']['expression_parent']==attempt['gid'] for r in e.archives['expression_visits']);assert out not in e.zero_active
 ok('mixed product remains unresolved and inherits local exploration; hand-written multiplication never invoked')
 i=e.paths['IS'];e.event('role-apply',[e.roles['multiply'],i,i]);finish(e)
 r=e.archives['role_applications'][-1];assert r['data']['mode']=='independent-product-witness';assert m.coordinates(e.records[r['data']['application_outputs'][0]-1]['data']['state'])==(-1,0)
 ok('existing i*i=-1 witness reused')
 a=base(m.Engine);a.event('expression-enable',[])
 for _ in range(3):
  a.event('role-work',[32]);a.event('expression-work',[128]);a.event('ordered',[8])
 finish(a);a.event('expression-work',[128]);assert a.archives['expression_cycles'] and a.archives['expression_links']
 assert not any(r['data']['command']=='role-apply' for r in a.archives['events'])
 assert not any(r['data']['applied_role']==a.roles['multiply'] and r['data']['mode']!='independent-product-witness' for r in a.archives['role_applications'])
 for r in a.archives['expression_cycles']:
  d=r['data'];v=[a.records[g-1]['data'] for g in d['expression_visits']];assert [x['local_turn'] for x in v]==['','I','II','III','IIII'];assert v[0]['state']==v[-1]['state']
  for x,y in zip(v,v[1:]):assert tuple(y['state'])==m.I(tuple(x['state']))
 for v in a.archives['expression_visits']:
  d=v['data'];st=m.ROOT
  for c in d['expanded_recipe']:st=m.I(st) if c=='I' else m.S(st)[0]
  assert list(st)==d['state']==a.records[d['path']-1]['data']['state']
 assert any(r['data']['local_turn']=='' and r['data']['expanded_recipe'].endswith('IIIIS') for r in a.archives['expression_visits'])
 ok('autonomous contextual role feedback and full local I cycles; S/I replay of every local visit')
 m.save(a,q);b=m.load(q);assert b.records==a.records and list(b.expression_queue)==list(a.expression_queue) and b.expression_pending_products==a.expression_pending_products
 a.event('expression-work',[16]);b.event('expression-work',[16]);assert structural(a)==structural(b)
 assert hashlib.sha256(open(p,'rb').read()).hexdigest()==sha
 ok('save/load deterministic continuation, original archive unchanged')
 v=b.archives['expression_visits'][0];db=m.witness_db(q,'characters');row=db.execute('SELECT payload FROM witness WHERE gid=?',(v['gid'],)).fetchone();db.close();assert row and json.loads(row[0])==v
 ok('expression visit in independent timestamp witness store')
 print('AUTONOMOUS',json.dumps(m.role_status(a),default=str));print('PATHS',len(a.paths),'RECORDS',len(a.records));print('DONE all assertions passed')
# Strictness also applies before expression mode is enabled.
e=base(m.Engine)
mixed=e.paths['SIS'];n=len(e.archives['role_applications'])
e.event('role-apply',[e.roles['multiply'],mixed,mixed]);finish(e)
assert len(e.archives['role_applications'])==n and e.expression_pending_products
ok('mixed products blocked even before expression mode is enabled')
# Restore monkeypatched base method to verify direct invocation fails closed.
m.Stage5Engine._role_recipe=original
try:e._role_recipe('multiply',[mixed,mixed])
except ValueError as err:assert 'no recipe generator' in str(err)
else:raise AssertionError('multiplication recipe generator still callable')
ok('direct multiply recipe request fails closed')
with tempfile.TemporaryDirectory() as tmp:
 p=str(pathlib.Path(tmp)/'legacy.json');legacy=base(old.Engine);mixed=legacy.paths['SIS'];legacy.event('role-apply',[legacy.roles['multiply'],mixed,mixed]);finish(legacy);old.save(legacy,p)
 digest=hashlib.sha256(open(p,'rb').read()).hexdigest()
 try:m.load(p)
 except ValueError as err:assert 'Legacy supplied multiplication' in str(err)
 else:raise AssertionError('legacy supplied product accepted')
 assert hashlib.sha256(open(p,'rb').read()).hexdigest()==digest
 ok('legacy supplied-product archive rejected without modification')
