"""Stage 71 ordinary exploration: no controlled operands or role labels supplied."""
from eie_stage65_fix14_test import module,init,fp,check
import gc,json,subprocess,sys,tempfile,shutil
from pathlib import Path
m=module('stage71','eie_foundation_v0_6_stage71_earned_function_reuse.py')
p=module('stage70','eie_foundation_v0_6_stage70_four_plane_workspace.py')
def start(mod):
 e=init(mod,True)
 for c in ('zero-holder-enable','symbolic-wabbits-enable','expression-import-enable','recursive-workspace-enable','four-plane-workspace-enable'):e.event(c,[])
 return e
if __name__=='__main__':
 e=start(m);old=start(p);e.event('ordered',[8]);old.event('ordered',[8]);check(fp(m,e)==fp(p,old),'Stage 70 historical prefix (8 units)');del old,e;gc.collect()
 e=start(m);boundary=len(e.records);e.event('emerged-function-reuse-enable',[])
 for work in (8,16,24,32):
  e.event('ordered',[8]);trials=[r for r in e.archives['shape_trials'] if 'emerged_function_witness' in r['data']];print('SLICE',work,len(e.records),'paths',len(e.paths),'generic trials',len(trials),flush=True)
 check(bool(trials),'ordinary automatic witness admission')
 core=set(e.core_definition_roles);late=[];noncore=[]
 for row in trials:
  d=row['data'];w=d['emerged_function_witness'];r,ins,outs=e.shape_by_witness[w];shape=d['shape_record'];t=row['gid'];assert d['shape_sources'][:len(ins)+1]==[r,*ins];assert all(q in e.sheet_master_returns for q in [w,r,*ins,*outs]);assert len(d['shape_slots'])>=len(ins)+1
  a=e.keys['shape_applications',m.canonical([shape,t,w])];ad=e._existing(a)['data'];assert ad['application_inputs']==ins and ad['application_outputs']==outs and ad['applied_role']==r
  assert all(e.recall_resource(slot,src)['record']['gid']==src for slot,src in zip(d['shape_slots'],[r,*ins]));assert all(t in e.sheet_local_returns.get(slot,{}) for slot in d['shape_slots'][:len(ins)+1])
  name=e._existing(r)['data']['name'];print('APPLICATION',t,w,r,name,ins,outs,a,flush=True)
  if r not in core:noncore.append(name)
  if r not in core and w>boundary:late.append((t,w,r,name))
 check(bool(noncore),'ordinary non-core witnessed function reuse without name-specific admission');check(bool(late),'newly arrived non-core witness used after activation');print('LATE',late,flush=True)
 check(len(e.core_definition_roles)==5 and e.operational_roles==set(e.roles.values()),'all five definitions and earned role links retained')
 audit=m.emergence_audit(e);print('AUDIT',audit['counts'],flush=True);check(not audit['failed'],'independent mathematical proof audit')
 f=m.replay(e.records);check(fp(m,f)==fp(m,e) and f.emerged_function_view()==e.emerged_function_view(),'full deterministic replay');del f;gc.collect()
 with tempfile.TemporaryDirectory() as td:
  path=Path(td)/'renamed.py';shutil.copyfile(m.__file__,path);check(m.BUILD_VERSION in subprocess.check_output([sys.executable,str(path),'--version'],text=True),'renamed build identity')
 print('FINAL',len(e.records),'roles',len(e.roles),'paths',len(e.paths),'generic',len(trials),'noncore',len(noncore),'late',len(late),flush=True)
