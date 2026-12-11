"""Stage 75: ordinary exploration, deterministic replay, then controlled checks."""
from eie_stage73_mixed_order_test import boot
from eie_stage65_fix14_test import module,fp,check
import gc,sys,subprocess,tempfile,shutil
from pathlib import Path
m=module('stage75','eie_foundation_v0_6_stage75_mixed_shortcuts.py')
p=module('stage74base','eie_foundation_v0_6_stage74_reciprocal_upgrades.py')
def start(mod,activate=False):
 e=boot(mod,True);e.event('reciprocal-upgrades-enable',[])
 if activate:e.event('mixed-shortcuts-enable',[])
 return e
if __name__=='__main__':
 a=start(m);b=start(p);a.event('ordered',[8]);b.event('ordered',[8]);check(fp(m,a)==fp(p,b),'historical Stage 74 prefix at eight units');del a,b;gc.collect()
 e=start(m,True)
 for n in (8,16,24,32):
  e.event('ordered',[8]);v=e.mixed_shortcuts_view();print('SLICE',n,len(e.records),'paths',len(e.paths),v,flush=True)
 check(len(e.core_definition_roles)==5 and e.operational_roles==set(e.roles.values()),'all five core and all earned role connections')
 check(bool(e.four_plane_view()) and bool(e.emerged_function_view()),'live and generic exact admission retained')
 for t in v['linked_shortcuts']:
  d=e._existing(t)['data'];w=d['emerged_function_witness'];role,ins,outs=e.shape_by_witness[w];app=e.keys['shape_applications',m.canonical([d['shape_record'],t,w])]
  for q in [role,w,*ins,*outs,*d['shape_slots'][:len(ins)+1]]:
   assert t in e.sheet_local_returns[q] and app in e.sheet_local_returns[q]
 check(bool(v['linked_shortcuts']),'proven shortcuts linked to actual role and holder sheets')
 for t in v['shortcut_reuses']:
  d=e._existing(t)['data'];old=e._existing(d['shortcut_reuse_origin'])['data'];w=d['emerged_function_witness'];role,ins,outs=e.shape_by_witness[w]
  assert old['emerged_function_witness']==w and d['shortcut_original_application']==e.keys['shape_applications',m.canonical([old['shape_record'],d['shortcut_reuse_origin'],w])]
  assert (d['shape_record'],d['shape_sources'])!=(old['shape_record'],old['shape_sources'])
  ad=e._existing(e.keys['shape_applications',m.canonical([d['shape_record'],t,w])])['data'];assert ad['application_inputs']==ins and ad['application_outputs']==outs
  print('REUSE',t,'from',d['shortcut_reuse_origin'],'witness',w,'role',role,'actual slots',len(d['shape_slots']),'expanded needed',d['shortcut_expanded_needed'],'expanded available',d['shortcut_expanded_capacity_available'],flush=True)
 check(bool(v['shortcut_reuses']),'ordinary distinct shortcut application')
 for t in v['upgrade_fills']:
  d=e._existing(t)['data'];old=e._existing(d['mixed_order_origin'])['data'];w=d['mixed_order_upgrade'];assert w>d['mixed_order_origin'];assert old['shape_slots']==d['shape_slots'];assert all(a is None or a==b for a,b in zip(old['shape_sources'],d['shape_sources']))
  assert e.keys.get(('shape_applications',m.canonical([d['shape_record'],t,w])))
  print('UPGRADE_FILL',t,d['mixed_order_origin'],w,flush=True)
 audit=m.emergence_audit(e);print('AUDIT',audit['counts'],flush=True);check(not audit['failed'],'independent mathematical proof audit')
 f=m.replay(e.records);check(fp(m,f)==fp(m,e) and f.mixed_shortcuts_view()==v,'full ordinary deterministic replay and upgrade reconstruction');del f;gc.collect()
 with tempfile.TemporaryDirectory() as td:
  q=Path(td)/'renamed.py';shutil.copyfile(m.__file__,q);check(m.BUILD_VERSION in subprocess.check_output([sys.executable,str(q),'--version'],text=True),'renamed-file identity')
 print('FINAL',len(e.records),len(e.paths),len(e.roles),v,flush=True)
