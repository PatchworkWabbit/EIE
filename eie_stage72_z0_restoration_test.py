"""Ordinary exploration and replay; no controlled operands."""
from eie_stage65_fix14_test import module,init,fp,check
import gc,subprocess,sys,tempfile,shutil
from pathlib import Path
m=module('stage72','eie_foundation_v0_6_stage72_z0_restoration.py')
p=module('stage71','eie_foundation_v0_6_stage71_earned_function_reuse.py')
def start(mod):
 e=init(mod,True)
 for c in ('zero-holder-enable','symbolic-wabbits-enable','expression-import-enable','recursive-workspace-enable','four-plane-workspace-enable','emerged-function-reuse-enable'):e.event(c,[])
 return e
if __name__=='__main__':
 a=start(m);b=start(p);a.event('ordered',[8]);b.event('ordered',[8]);check(fp(m,a)==fp(p,b),'historical Stage 71 structural prefix (8 units)');del a,b;gc.collect()
 e=start(m);e.event('z0-restoration-enable',[])
 for n in (8,16,24,32):
  e.event('ordered',[8]);live=e.four_plane_view();exact=[r for r in e.archives['shape_trials'] if 'emerged_function_witness' in r['data']];print('SLICE',n,len(e.records),'paths',len(e.paths),'live offers',len(live),'exact offers',len(exact),flush=True)
 check(len(e.core_definition_roles)==5 and e.operational_roles==set(e.roles.values()),'all five Z0 definitions and all earned roles retained')
 for name,d in e.core_definition_view()['definitions'].items():
  assert d['constructor_link'] is not None and d['witness_link'] is not None
  assert d['role'] in e.sheet_master_returns and d['earned_witness'] in e.sheet_master_returns
  print('CORE',name,d,flush=True)
 assert e.paths[''] in e.sheet_master_returns
 check(bool(live) and bool(exact),'both original live and generic exact witness routes occur naturally')
 for v in live:
  d=e._existing(v['trial'])['data'];assert v['trial'] in e.sheet_local_returns[v['owner']];assert d['plane_definition']==e.core_definition_roles[d['plane_operation']];assert d['shape_sources'][:2]==[d['plane_operation'],v['path']]
  print('LIVE',v,flush=True)
 check(any(v['primitive_uses'] or v['split_uses'] for v in live),'restored route produces actual live primitive or splitter execution')
 for t in exact:
  w=t['data']['emerged_function_witness'];role,ins,outs=e.shape_by_witness[w];ad=e._existing(e.keys['shape_applications',m.canonical([t['data']['shape_record'],t['gid'],w])])['data'];assert ad['application_inputs']==ins and ad['application_outputs']==outs and ad['applied_role']==role
  assert all(q in e.sheet_master_returns for q in [w,role,*ins,*outs]);print('EXACT',t['gid'],w,role,ins,outs,flush=True)
 check(any(e.shape_by_witness[t['data']['emerged_function_witness']][0] not in e.core_definition_roles for t in exact),'generic non-core reuse survives restoration')
 audit=m.emergence_audit(e);print('AUDIT',audit['counts'],flush=True);check(not audit['failed'],'independent mathematical proof audit')
 f=m.replay(e.records);check(fp(m,f)==fp(m,e) and f.four_plane_view()==live and f.emerged_function_view()==e.emerged_function_view(),'full deterministic replay of both routes');del f;gc.collect()
 with tempfile.TemporaryDirectory() as td:
  path=Path(td)/'renamed.py';shutil.copyfile(m.__file__,path);check(m.BUILD_VERSION in subprocess.check_output([sys.executable,str(path),'--version'],text=True),'renamed build identity')
 print('FINAL',len(e.records),'roles',len(e.roles),'paths',len(e.paths),'live',len(live),'exact',len(exact),flush=True)
