"""Fix 18: ordinary event replay and separate controlled four-plane execution."""
from eie_stage65_fix14_test import module,init,fp,check
import json,gc,sys,subprocess,tempfile,shutil
from pathlib import Path
m=module('stage70','eie_foundation_v0_6_stage70_four_plane_workspace.py')
p=module('stage69','eie_foundation_v0_6_stage69_recursive_workspace.py')
def start(mod):
 e=init(mod,True)
 for c in ('zero-holder-enable','symbolic-wabbits-enable','expression-import-enable','recursive-workspace-enable'):e.event(c,[])
 return e
if __name__=='__main__':
 e=start(m);old=start(p);e.event('ordered',[8]);old.event('ordered',[8]);check(fp(m,e)==fp(p,old),'historical Stage 69 prefix');del old;gc.collect()
 e.event('four-plane-workspace-enable',[])
 for work in (16,24,32):
  e.event('ordered',[8]);v=e.four_plane_view();print('SLICE',work,len(e.records),len(e.paths),len(v),json.dumps(v),flush=True)
 for v in e.four_plane_view():
  t=e._existing(v['trial'])['data'];d=e._existing(v['import'])['data'];assert d['status']=='complete association' and v['path'] in [d['expression_resources'][i] for i in (0,2,4)];assert t['plane_definition']==e.core_definition_roles[t['plane_operation']];assert t['shape_sources'][:2]==[t['plane_operation'],v['path']];assert v['trial'] in e.sheet_local_returns[v['owner']];assert all(q is None for q in t['shape_sources'][2:]);assert t['plane_origin_trial']==d['expression_trial']
 check(bool(e.four_plane_view()),'natural expression-to-workspace admissions with original owner and actual capacity')
 check(len(e.core_definition_roles)==5 and e.operational_roles==set(e.roles.values()),'five core definitions and all earned role links retained')
 a=m.emergence_audit(e);check(not a['failed'],'ordinary independent mathematical audit');print('AUDIT',json.dumps(a['counts']),flush=True)
 f=m.replay(e.records);check(fp(m,f)==fp(m,e) and f.four_plane_view()==e.four_plane_view(),'full ordinary deterministic replay');del f;gc.collect()
 print('ORDINARY FINAL',len(e.records),'roles',len(e.roles),'paths',len(e.paths),'uses',len(e.archives['operational_primitive_uses']),'splits',len(e.archives['recursive_splitter_uses']),flush=True)
 shape=next(q for q,n in e._expression_compatible_shapes([e.roles['I'],e.paths['']]) if n==2)
 for direction in m.DIRECTIONS:
  for action in ('I','S'):
   role=e.roles[action];recipe=next(r['data']['recipe'] for r in e.archives['paths'] if r['data']['state'][0]==direction)
   while recipe+'S' in e.paths:recipe+='S'
   recipe+='S';anchor,_=e.walk(recipe);assert recipe+action not in e.paths
   seq=[role,anchor];trial=e._shape_candidate(shape,seq);e._workspace_offer(shape,trial,tuple(seq),None,0,2,role,[anchor]);idx=next(i for i,x in enumerate(e.live_waiting) if x[2:4]==(role,anchor));e.live_waiting.rotate(-idx);e._workspace_live()
   g=e.keys['operational_primitive_uses',m.canonical([role,anchor])];d=e._existing(g)['data'];p=e._existing(d['operation_path'])['data'];assert p['recipe']==recipe+action and p['parent']==anchor and e._existing(anchor)['data']['state'][0]==direction;assert e._existing(e.keys['zero_returns',str(d['operation_binding'])])['data']['source_record']==d['operation_path'];print('PASS controlled',direction,action,recipe,p['recipe'],m.number_name(m.coordinates(p['state'])),g,flush=True)
 with tempfile.TemporaryDirectory() as td:
  path=Path(td)/'renamed.py';shutil.copyfile(m.__file__,path);check(m.BUILD_VERSION in subprocess.check_output([sys.executable,str(path),'--version'],text=True),'renamed build identity')
