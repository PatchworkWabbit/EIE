"""Fix 9 tests. Requires earlier Stage 55–58 engines and test helpers."""
from eie_stage57_fix7_test import start,mod
from pathlib import Path
import tempfile,sys,subprocess,shutil
old=mod('prior58','eie_foundation_v0_6_stage58_zn_inheritance.py')
new=mod('stage59','eie_foundation_v0_6_stage59_execution_recovery.py')
def init(m):
 e=start(m);e.event('master-update-enable',[]);e.event('ordered',[8]);e.event('zn-inheritance-enable',[]);return e

def verify(e):
 fresh=0
 for r in e.archives['execution_recovery_uses']:
  d=r['data'];g=d['repair_request'];b=d['repair_binding'];slot=d['repair_owner'];old=e._existing(g)['data'];ret=e.keys['zero_returns',str(b)];release=e.keys['zero_releases',str(b)]
  assert old['constructor_path'] is None and old['constructor_execution'] is None
  assert old['constructor_owner']==slot and old['constructor_binding']==d['repair_original_binding'] and old['constructor_source']==d['repair_source']
  assert d['repair_original_binding']<g<b<d['repair_spring']<r['gid']<ret<release
  assert e.keys['zero_releases',str(d['repair_original_binding'])]<b
  assert e._recovery_witness(g)==(d['repair_witness'],d['repair_path'],d['repair_execution'],d['repair_chain'])
  assert e._existing(b)['data']['birth_sources']==[slot,g]
  assert e._existing(ret)['data']['execution_recovery_use']==r['gid']
  assert {r['gid'],g,d['repair_path'],d['repair_execution']}<=set(e._existing(ret)['data']['master_update_resources'])
  assert ret in e.sheet_master_returns[r['gid']]
  assert d['repair_steps'] and len(d['repair_steps'])==len(d['repair_outputs'])
  anchor=d['repair_path']
  for step,out in zip(d['repair_steps'],d['repair_outputs']):
   t=e._existing(step)['data'];info=e._shared_transition(out);assert info[1]==anchor and info[2]==t['spring_execution'] and t['spring_owner']==slot and t['spring_binding']==b
   assert out in e._existing(ret)['data']['master_update_paths'];anchor=out
   fresh+=t['kind']=='new local primitive transition'
  assert e.execution_recovered[g]==r['gid'] and all(g not in q for q in e.execution_pending.values())
  assert {g,slot,b,d['repair_original_binding'],d['repair_execution'],*d['repair_outputs']}<=new.references(r)
  print('recovery',r['gid'],'original',g,'owner',slot,'witness',d['repair_witness'],'anchor',d['repair_path'],'outputs',d['repair_outputs'],flush=True)
 return len(e.execution_recovered),fresh

if __name__=='__main__':
 a=init(old);e=init(new)
 assert [old.structural_record(r) for r in a.records]==[new.structural_record(r) for r in e.records]
 print('PASS historical Stage 58 prefix',len(e.records),flush=True);del a
 prior=list(e.records);e.event('execution-recovery-enable',[]);assert e.records[:len(prior)]==prior;del prior
 for _ in range(4):
  e.event('ordered',[8]);print('ordinary',len(e.records),e.execution_recovery_view(),flush=True)
  if e.execution_recovered:break
 result=verify(e);assert result[0]>0;print('PASS natural recovery and explicit master return',result,flush=True)
 assert len(e.core_definition_roles)==5 and e.operational_roles==set(e.roles.values());print('PASS five foundational connections and earned role links',flush=True)
 f=new.replay(e.records);assert f.execution_recovered==e.execution_recovered and f.execution_pending==e.execution_pending and verify(f)==result;print('PASS deterministic replay',flush=True);del f
 with tempfile.TemporaryDirectory() as td:
  path=Path(td)/'renamed.py';shutil.copyfile(new.__file__,path);assert new.BUILD_VERSION in subprocess.check_output([sys.executable,str(path),'--version'],text=True)
 print('PASS renamed version identity',flush=True)
 if '--json-persistence' in sys.argv:
  with tempfile.TemporaryDirectory() as td:
   path=str(Path(td)/'archive.json');new.stage3_save(e,path);f=new.load(path);assert f.records==e.records and f.execution_pending==e.execution_pending and verify(f)==result
  print('PASS JSON/checkpoint reload; SQLite excluded',flush=True)
 # Controlled negative fixture only: use a real binding and reciprocal edge,
 # but do not persist this manually initiated association as ordinary work.
 slot=next(iter(e.learning_lineage));shape=e._existing(e.learning_lineage[slot])['data']['learning_shape']
 candidates=[q for q in (2,1,205) if q!=slot]
 for source in candidates:
  peer=e.walk_next.get((source,e.constructor_local_cursor.get((slot,source))))
  if peer is None or peer in (0,slot,e.master_identity,e.constructor_address):continue
  if e._typed_path(peer) is not None:continue
  if e._existing(peer)['family']=='paths' and e._existing(peer)['data'].get('action') in ('I','S'):continue
  if e._existing(source)['family']=='relations' or e._existing(peer)['family']=='relations':continue
  b=e._associate(slot,source,association_family=e._existing(source)['family'],learning_shape=shape)
  g=e._constructor_local_step(slot,b,source);assert g and e._recovery_witness(g) is None
  e._release_zero(slot);n=len(e.execution_recovered);assert g in e.execution_pending[slot]
  item=e._birth_next(slot);assert item is None or item[1]!='execution-recovery';assert g in e.execution_pending[slot] and len(e.execution_recovered)==n
  print('PASS controlled unsupported witness remains pending',g,flush=True);break
 else:raise AssertionError('No eligible controlled negative fixture')
