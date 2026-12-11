"""Stage77: ordinary deterministic test; separate controlled shared merge requests."""
from eie_stage76_fix19d_test import boot,xy,verify
from eie_stage75_fix19bc_test import module,fp,check
import sys,gc,subprocess,tempfile,shutil
from pathlib import Path
m=module('stage77','eie_foundation_v0_6_stage77_shared_merger.py')
p=module('stage76base','eie_foundation_v0_6_stage76_component_composition.py')
def start(mod,active=True):
 e=boot(mod)
 if active:e.event('shared-merger-enable',[])
 return e

def controlled():
 e=start(m);e.event('ordered',[8]);e.walk('SS');e._drain_arrivals();e._shape_index_arrivals()
 a,_=e.walk('SISIII');b,_=e.walk('SSISIII');e._drain_arrivals();e._shape_index_arrivals()
 assert 'SISIIISSISIII' not in e.paths
 role=e.roles['merge'];key=m.canonical([role,[a,b]])
 shapes=[q for q,n in e._expression_compatible_shapes([a,b]) if n==2]
 print('AVAILABLE_TWO_SLOT_SHAPES',shapes,flush=True)
 assert len(shapes)>=2
 t1=e._shape_candidate(shapes[0],[a,b]);t2=e._shape_candidate(shapes[1],[a,b])
 assert t1!=t2 and len(e.merge_readers[key])>=2
 check(sum(q[3]==('recursive-merge',(a,b)) for q in e.live_waiting)==1,'two original workspaces share one queued construction')
 for j in range(40):
  if ('recursive_merger_uses',key) in e.keys:break
  i=next((i for i,q in enumerate(e.live_waiting) if q[3]==('recursive-merge',(a,b))),None)
  assert i is not None;e.live_waiting.rotate(-i);e._workspace_live()
  for i,q in enumerate(e.live_waiting):
   if type(q[3]) is int and e._existing(q[1])['data'].get('component_parent_trial')==t1:
    e.live_waiting.rotate(-i);e._workspace_live();break
  e._shape_index_arrivals()
 else:raise AssertionError('merge never completed')
 e._shape_index_arrivals();g=e.keys['recursive_merger_uses',key];d=e._existing(g)['data'];out=d['merge_path'];assert xy(e._existing(out)['data']['recipe'])==(3,2,0)
 for sh,t in zip(shapes[:2],[t1,t2]):
  app=e.keys['shape_applications',m.canonical([sh,t,g])];assert e._existing(app)['data']['application_outputs']==[out];assert (t,g) in e.merge_delivered
  assert g in e.sheet_local_returns[t];print('ORIGINAL_WORKSPACE',sh,t,'application',app,'shared proof',g,'output',out,flush=True)
 check(True,'both original requesting workspaces receive exact proof and original slots')
 # A third, already completed request must not disappear behind the global key.
 opts=[(q,n) for q,n in e._expression_compatible_shapes([role,a,b]) if n>=3]
 assert opts
 sh,n=opts[0];t3=e._shape_candidate(sh,[role,a,b]+[None]*(n-3));e._merger_offer(sh,t3,role,[a,b]);e._shape_index_arrivals()
 check((t3,g) in e.merge_delivered and e.keys['shape_applications',m.canonical([sh,t3,g])]>g,'later requester receives previously completed proof')
 check(sum(r['key']==key for r in e.archives['recursive_merger_uses'])==1,'original proof is not duplicated')
 # Same destination, different orientation is not the same ordered input.
 c,_=e.walk('SIS');e._drain_arrivals();e._shape_index_arrivals()
 assert xy(e._existing(a)['data']['recipe'])[:2]==xy(e._existing(c)['data']['recipe'])[:2] and a!=c
 t4=e._shape_candidate(shapes[0],[c,b]);e._shape_index_arrivals()
 check((t4,g) not in e.merge_delivered and m.canonical([role,[c,b]])!=key,'equal destination but different orientation does not reuse wrong join')
 check(not m.emergence_audit(e)['failed'],'independent mathematical proof audit')
 print('CONTROLLED',e.shared_merger_view(),flush=True)

def ordinary():
 a=start(m,False);b=start(p,False);a.event('ordered',[8]);b.event('ordered',[8]);check(fp(m,a)==fp(p,b),'historical Stage 76 prefix');del a,b;gc.collect()
 e=start(m)
 for n in (8,16,24,32):
  e.event('ordered',[8]);v=e.shared_merger_view();print('SLICE',n,len(e.records),'paths',len(e.paths),'requests',v['ordered_requests'],'readers',v['requesting_workspaces'],'delivered',len(v['delivered']),'shared completed',v['shared_completed_keys'],'pending',v['pending'],flush=True)
 check(len(e.core_definition_roles)==5 and e.operational_roles==set(e.roles.values()),'all five core and earned role links')
 audit=m.emergence_audit(e);check(not audit['failed'],'independent mathematical proof audit');print('AUDIT',audit['counts'],flush=True)
 v=e.shared_merger_view();f=m.replay(e.records);check(fp(m,f)==fp(m,e) and f.shared_merger_view()==v,'full ordinary deterministic replay');del f;gc.collect()
 with tempfile.TemporaryDirectory() as td:
  q=Path(td)/'renamed.py';shutil.copyfile(m.__file__,q);check(m.BUILD_VERSION in subprocess.check_output([sys.executable,str(q),'--version'],text=True),'renamed-file identity')
 print('FINAL',len(e.records),len(e.paths),len(e.roles),v,flush=True)
if __name__=='__main__':(controlled if sys.argv[-1]=='controlled' else ordinary)()
