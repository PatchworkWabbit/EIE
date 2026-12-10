"""Fix 8 regression test. Run alongside preceding Stage 55–58 engines/tests."""
from eie_stage57_fix7_test import start,mod
from pathlib import Path
import subprocess,sys,tempfile,shutil
old=mod('prior57','eie_foundation_v0_6_stage57_master_update.py')
new=mod('stage58','eie_foundation_v0_6_stage58_zn_inheritance.py')
def verify(e):
 fresh=0; direct=0
 for r in e.archives['zn_inheritance_uses']:
  d=r['data'];slot=d['inherit_owner'];b=d['inherit_binding'];ret=d['inherit_return'];origin=d['inherit_origin'];anchor=d['inherit_path'];line=d['inherit_lineage'];end=e.keys['zero_returns',str(b)];release=e.keys['zero_releases',str(b)]
  assert origin<ret<=e._existing(slot)['data']['birth_cutoff']<slot<b<d['inherit_spring']<r['gid']<end<release
  rd=e._existing(ret)['data'];assert rd['master_update_owner']==origin and anchor in rd['master_update_paths'] and ret in e.sheet_master_returns[anchor]
  assert e.learning_lineage[slot]==line and e._existing(line)['data']['learning_owner']==slot
  assert e._existing(b)['data']['birth_sources']==[origin,ret] and e._existing(b)['data']['birth_scope']=='handover'
  assert e._existing(end)['data']['inherit_use']==r['gid'] and e._existing(end)['data']['spring_steps']==d['inherit_steps']
  assert e._existing(d['inherit_spring'])['data']['spring_anchor']==anchor
  assert d['inherit_steps'] and len(d['inherit_steps'])==len(d['inherit_outputs'])
  direct+=origin==d['inherit_predecessor']
  turned=False;direction=e._existing(anchor)['data']['state'][0]
  for g,path in zip(d['inherit_steps'],d['inherit_outputs']):
   t=e._existing(g)['data'];a,parent,ex,before,after=e._shared_transition(path)
   assert b<g<r['gid'] and parent==anchor and t['spring_anchor']==anchor and t['spring_execution']==ex and t['spring_binding']==b and t['spring_owner']==slot
   assert a==('S' if turned and before[0]==direction else 'I')
   assert path in e._existing(end)['data']['master_update_paths'] and end in e.sheet_master_returns[path]
   fresh+=t['kind']=='new local primitive transition';anchor=path;turned=a=='I'
  assert {ret,origin,b,slot,line,d['inherit_path'],*d['inherit_outputs'],*d['inherit_steps']}<=new.references(r)
  print('inheritance',r['gid'],'origin',origin,'return',ret,'owner',slot,'path',d['inherit_path'],'outputs',d['inherit_outputs'],'predecessor',d['inherit_predecessor'],flush=True)
 return len(e.archives['zn_inheritance_uses']),fresh,direct
if __name__=='__main__':
 a=start(old);e=start(new)
 for x in (a,e):x.event('master-update-enable',[]);x.event('ordered',[8])
 assert [old.structural_record(r) for r in a.records]==[new.structural_record(r) for r in e.records]
 print('PASS historical Stage 57 prefix',len(a.records),flush=True);prior=list(e.records);e.event('zn-inheritance-enable',[]);assert e.records[:len(prior)]==prior
 for n in (8,8):
  e.event('ordered',[n]);print('ordinary',len(e.records),e.zn_inheritance_view(),flush=True)
 result=verify(e);assert result[0]>0;print('PASS natural inheritance provenance and actual execution',result,flush=True)
 assert len(e.core_definition_roles)==5 and e.operational_roles==set(e.roles.values());print('PASS five core definitions and earned role connectivity',flush=True)
 del a,prior
 f=new.replay(e.records);assert f.inherited_use_by_binding==e.inherited_use_by_binding and f.inherited_handover_paths==e.inherited_handover_paths and verify(f)==result;print('PASS deterministic replay',flush=True);del f
 with tempfile.TemporaryDirectory() as td:
  path=Path(td)/'renamed.py';shutil.copyfile(new.__file__,path);assert new.BUILD_VERSION in subprocess.check_output([sys.executable,str(path),'--version'],text=True)
 print('PASS renamed version identity',flush=True)
 if '--json-persistence' in sys.argv:
  with tempfile.TemporaryDirectory() as td:
   path=str(Path(td)/'archive.json');new.stage3_save(e,path);f=new.load(path);assert f.records==e.records and verify(f)==result
  print('PASS JSON and checkpoint reload; SQLite excluded',flush=True)
