from eie_stage81_path_shapes_test import start as boot,audit
from eie_stage75_fix19bc_test import module,fp,check
import sys,gc
m=module('stage82','eie_foundation_v0_6_stage82_verified_continuation.py')
p=module('stage81old','eie_foundation_v0_6_stage81_path_shapes.py')
def start(active=True):
 e=boot(m)
 if active:e.event('verified-continuation-enable',[])
 return e
def check_returns(e):
 for owner,pool in e.continuation_checkpoints.items():
  for step,ret in pool.items():
   d=e._existing(ret)['data'];t=e._existing(step)['data'];assert d['master_update_owner']==owner and d['master_update_steps'][-1]==step and t['spring_owner']==owner and t['spring_path'] in d['master_update_paths']
 for r in e.archives['zero_bindings']:
  d=r['data']
  if d.get('birth_scope')!='verified-continuation':continue
  ret=e.keys['zero_returns',str(r['gid'])];v=e._existing(ret)['data'];assert v['master_update_owner']==d['slot_record'];assert e._existing(v['master_update_steps'][0])['data']['spring_anchor']==d['continuation_path'];assert d['continuation_return']<r['gid']<ret
  print('CONTINUATION',r['gid'],'owner',d['slot_record'],'previous',d['continuation_step'],'prior return',d['continuation_return'],'new return',ret,flush=True)
def ordinary(n):
 e=start()
 for i in range(8,n+1,8):
  e.event('ordered',[8]);print('SLICE',i,len(e.records),e.continuation_view(),e.local_wabbit_view(),flush=True)
 check_returns(e);print('SHAPES',audit(e),flush=True);check(len(e.core_definition_roles)==5 and e.operational_roles==set(e.roles.values()),'all core and earned role links');a=m.emergence_audit(e);check(not a['failed'],'independent mathematical checks');print('AUDIT',a['counts'],flush=True)
 f=m.replay(e.records);check(fp(m,f)==fp(m,e) and f.continuation_checkpoints==e.continuation_checkpoints and f.continuation_view()==e.continuation_view(),'full deterministic replay and checkpoint reconstruction');del f;gc.collect()
def compat():
 e=start(False);old=boot(p);e.event('ordered',[8]);old.event('ordered',[8]);check(fp(m,e)==fp(p,old),'historical Stage 81 prefix');del old;gc.collect();e.event('verified-continuation-enable',[]);e.event('ordered',[8]);f=m.replay(e.records);check(fp(m,f)==fp(m,e),'historical activation replay')
def controlled():
 e=start();e.event('ordered',[24]);candidates=[s for s in e.continuation_checkpoints if e._continuation_candidate(s) is not None and s not in e.zero_active];assert candidates
 slot=candidates[0];path,step,ret=e._continuation_candidate(slot);ld=e._existing(e.learning_lineage[slot])['data'];shape=ld['learning_shape'];before=e.spring_continuations.get(slot);print('CONTROLLED checkpoint',slot,path,step,ret,'main spring',before,flush=True)
 # Force exhausted association route only for fixture. No archive or mathematical state altered.
 orig=m.Stage81Engine._birth_next;m.Stage81Engine._birth_next=lambda self,s:None
 q=e.execution_pending.get(slot);saved=list(q) if q is not None else []
 if q is not None:q.clear()
 try:item=e._birth_next(slot)
 finally:
  m.Stage81Engine._birth_next=orig
  if q is not None:q.extend(saved)
 assert item==(path,'verified-continuation',slot,ret),item
 b=e._associate(slot,path,association_family='paths',learning_shape=shape,birth_scope=item[1],birth_sources=[slot,ret]);e._return_zero(slot,b,path,[path],'inherited learning association return',learning_shape=shape);e._release_zero(slot);e._drain_arrivals();e._shape_index_arrivals();check_returns(e)
 assert e._continuation_candidate(slot)[1]!=step;check(not m.emergence_audit(e)['failed'],'controlled independent math audit');print('CONTROLLED',e.continuation_view(),flush=True)
if __name__=='__main__':
 if 'compat' in sys.argv:compat()
 elif 'controlled' in sys.argv:controlled()
 else:ordinary(int(sys.argv[1]) if len(sys.argv)>1 else 32)
