"""Fix 7 isolated tests. Requires Stage 56 test and engines beside this file."""
import tempfile,shutil,subprocess,sys
from pathlib import Path
from eie_stage56_fix6_test import init,check,mod
old=mod('prior56','eie_foundation_v0_6_stage56_local_pre_return.py')
new=mod('stage57','eie_foundation_v0_6_stage57_master_update.py')
def start(m):
 e=init(m);e.event('local-pre-return-enable',[]);return e

def verify(e):
 modes={};fresh=0
 for ret,resources in e.master_update_returns.items():
  row=e._existing(ret);d=row['data'];b=d['binding_record'];owner=d['slot_record'];release=e.keys['zero_releases',str(b)]
  assert b<ret<release and owner==d['master_update_owner'] and owner not in e.zero_active
  assert tuple(d['master_update_resources'])==resources and len(set(resources))==len(resources)
  assert set(resources)<=new.references(row) and all(q<ret for q in resources)
  for q in resources:
   assert ret in e.sheet_master_returns[q] and ret in e.sheet_local_returns[owner][q]
   assert ret in e.recall_resource(e.master_identity,q)['master_returns']
   assert (e.master_identity,q) in e.walk_edges and (owner,q) in e.walk_edges
  for g in d['master_update_steps']:
   t=e._existing(g)['data'];assert b<g<ret and t['spring_binding']==b and t['spring_owner']==owner
   assert t['spring_path'] in d['master_update_paths'] and t['spring_execution'] in resources
   assert t['spring_path'] in e.zero_return_seen and e.returned_path_records[t['spring_path']]
   fresh+=t['kind']=='new local primitive transition'
  if d.get('local_pre_return'):
   check(e,e._existing(d['local_pre_return']))
   assert d['master_update_paths']==e._existing(d['local_pre_return'])['data']['local_paths']
  modes[d['mode']]=modes.get(d['mode'],0)+1
 assert modes and fresh>0
 return modes,fresh

if __name__=='__main__':
 a=start(old);b=start(new);a.event('ordered',[8]);b.event('ordered',[8]);assert [old.structural_record(r) for r in a.records]==[new.structural_record(r) for r in b.records];print('PASS identical Stage 56 historical prefix',len(a.records),flush=True)
 old_records=list(b.records);b.event('master-update-enable',[]);assert b.records[:len(old_records)]==old_records
 for n in (8,8):
  b.event('ordered',[n]);print('ordinary',len(b.records),b.master_update_view(),flush=True)
 modes,fresh=verify(b);print('PASS ordinary handover ordering, original binding, master/local recall, returned-path reuse index',modes,'fresh',fresh,flush=True)
 assert len(b.core_definition_roles)==5 and b.operational_roles==set(b.roles.values())
 a.event('ordered',[16]);assert (a.ordered_spine,a.ordered_turn,a.ordered_units,a.ordered_stage)==(b.ordered_spine,b.ordered_turn,b.ordered_units,b.ordered_stage)
 print('PASS all five definitions, earned role links and master progression',flush=True)
 f=new.replay(b.records);assert f.master_update_returns==b.master_update_returns;assert verify(f)==(modes,fresh);print('PASS deterministic replay and rebuilt handover indexes',flush=True)
 del f,a
 with tempfile.TemporaryDirectory() as td:
  dest=Path(td)/'archive.json';new.stage3_save(b,str(dest));f=new.load(str(dest));assert f.records==b.records and f.master_update_view()==b.master_update_view();assert verify(f)==(modes,fresh)
 print('PASS JSON/checkpoint save and reload; SQLite excluded',flush=True)
 with tempfile.TemporaryDirectory() as td:
  p=Path(td)/'renamed.py';shutil.copyfile(new.__file__,p);assert new.BUILD_VERSION in subprocess.check_output([sys.executable,str(p),'--version'],text=True)
 print('PASS renamed version identity',flush=True)
