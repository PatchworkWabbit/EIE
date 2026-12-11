"""Stage 78: ordinary exploration and separate controlled directional tests.
Run with previous test helpers and engine builds beside this file.
"""
from eie_stage77_fix19d_test import start as boot
from eie_stage76_fix19d_test import xy
from eie_stage75_fix19bc_test import module,fp,check
import sys,gc,subprocess,tempfile,shutil
from pathlib import Path
m=module('stage78','eie_foundation_v0_6_stage78_directional_shortcuts.py')
p=module('stage77base','eie_foundation_v0_6_stage77_shared_merger.py')
def start(mod,enable=True):
 e=boot(mod)
 if enable:e.event('directional-shortcuts-enable',[])
 return e

def verify(e):
 v=e.directional_shortcut_view()
 assert set(v['roles'])=={'hI','rI','full_turn'}
 assert v['roles']['hI']['recipe']=='II' and v['roles']['rI']['recipe']=='III'
 for g in v['executions']:
  d=e._existing(g)['data'];role=d['turn_role'];a=e._existing(d['turn_anchor'])['data'];b=e._existing(d['turn_path'])['data'];pat=e._existing(d['turn_prefix'])['data']['recipe']
  assert b['recipe']==a['recipe']+pat
  x,y,t=xy(a['recipe']);assert xy(b['recipe'])==(x,y,(t+len(pat))%4)
  assert len(d['turn_execution_chain'])==len(pat)
  cursor=d['turn_anchor']
  for q in d['turn_execution_chain']:
   ex=e._existing(q)['data'];assert ex['action']=='I';assert ex['before']==e._existing(cursor)['data']['state'];cursor=e.paths[e._existing(cursor)['data']['recipe']+'I']
   assert e._existing(cursor)['data']['execution']==q
  assert cursor==d['turn_path']
  assert e.shape_by_witness[g]==(role,[d['turn_source']],[cursor])
  assert all(g in e.sheet_local_returns[q] for q in (role,d['turn_owner'],d['turn_trial'],d['turn_source'],cursor))
 return v

def controlled():
 e=start(m);e.event('ordered',[8]);
 e.walk('SIS');e._drain_arrivals();e._shape_index_arrivals()
 # Four distinct mixed-coordinate orientations, and four oriented zeros.
 roots=['SISIII','SIS','SISI','SISII','','I','II','III']
 total=0
 for recipe in roots:
  anchor,_=e.walk(recipe);e._drain_arrivals();e._shape_index_arrivals()
  for name in ('hI','rI','full_turn'):
   role=e.roles[name];k=m.canonical([role,[anchor]])
   opts=[(q,n) for q,n in e._expression_compatible_shapes([role,anchor]) if n>=2]
   assert opts,(name,recipe)
   shape,n=opts[0];seq=[role,anchor]+[None]*(n-2);t=e._shape_candidate(shape,seq,symbolic_needed_capacity=2)
   e._workspace_offer(shape,t,tuple(seq),None,0,2,role,[anchor])
   for j in range(20):
    if e.shape_known_all.get(k):break
    i=next((i for i,q in enumerate(e.live_waiting) if q[2]==role and q[3]==('earned-turn',anchor)),None)
    assert i is not None,(name,recipe);e.live_waiting.rotate(-i);e._workspace_live()
   else:raise AssertionError('turn did not execute')
   ws=[g for g,outs in e.shape_known_all[k] if e._existing(g)['data'].get('turn_role')==role]
   assert ws,(name,recipe,e.shape_known_all[k]);g=ws[0];d=e._existing(g)['data'];out=d['turn_path'];assert xy(e._existing(out)['data']['recipe'])==(xy(recipe)[0],xy(recipe)[1],(xy(recipe)[2]+len(e._turn_contract(role)[2]))%4)
   assert ('shape_applications',m.canonical([shape,t,g])) in e.keys
   # Another distinct compatible original requester must get exact proof.
   if total==0:
    assert len(opts)>=2
    sh2,n2=opts[1];seq2=[role,anchor]+[None]*(n2-2);t2=e._shape_candidate(sh2,seq2,symbolic_needed_capacity=2);e._workspace_offer(sh2,t2,tuple(seq2),None,0,2,role,[anchor]);assert ('shape_applications',m.canonical([sh2,t2,g])) in e.keys
    print('PASS separate requester shares exact turn proof',t,t2,g,flush=True)
   total+=1
   print('TURN',name,repr(recipe),xy(recipe),'->',xy(e._existing(out)['data']['recipe']),'proof',g,'slot',d['turn_owner'],flush=True)
 check(total==24,'all 24 mixed-coordinate and oriented-zero cases')
 # Existing S uses new orientation, not an overwritten original destination.
 role=e.roles['rI'];a=e.paths['SISIII'];g=next(g for g,outs in e.shape_known_all[m.canonical([role,[a]])] if e._existing(g)['data'].get('turn_role')==role);out=e._existing(g)['data']['turn_path'];op=e.roles['S'];sh,n=next((q,n) for q,n in e._expression_compatible_shapes([op,out]) if n>=2);seq=[op,out]+[None]*(n-2);t=e._shape_candidate(sh,seq);e._workspace_offer(sh,t,tuple(seq),None,0,2,op,[out]);
 if not e.shape_known_all.get(m.canonical([op,[out]])):
  i=next(i for i,q in enumerate(e.live_waiting) if q[2]==op and q[3]==out);e.live_waiting.rotate(-i);e._workspace_live()
 ans=e.shape_known_all[m.canonical([op,[out]])][0][1][0];assert xy(e._existing(ans)['data']['recipe'])==(1,0,3);print('PASS S after rI',out,ans,xy(e._existing(ans)['data']['recipe']),flush=True)
 v=verify(e);check(not m.emergence_audit(e)['failed'],'independent mathematical proof audit');print('CONTROLLED',len(e.records),len(e.paths),v,flush=True)

def ordinary():
 a=start(m,False);b=start(p,False);a.event('ordered',[8]);b.event('ordered',[8]);check(fp(m,a)==fp(p,b),'historical Stage 77 prefix');del a,b;gc.collect()
 e=start(m)
 for n in (8,16,24,32):
  e.event('ordered',[8]);v=verify(e);print('SLICE',n,len(e.records),'paths',len(e.paths),'turn uses',len(v['executions']),'pending',len(v['pending_trials']),'merge',e.shared_merger_view(),flush=True)
 check(len(e.core_definition_roles)==5 and e.operational_roles==set(e.roles.values()),'all five foundational and earned role links')
 v=verify(e);audit=m.emergence_audit(e);check(not audit['failed'],'independent mathematical proof audit');print('AUDIT',audit['counts'],flush=True)
 f=m.replay(e.records);check(fp(m,f)==fp(m,e) and f.directional_shortcut_view()==v,'full ordinary deterministic replay');del f;gc.collect()
 with tempfile.TemporaryDirectory() as td:
  q=Path(td)/'renamed.py';shutil.copyfile(m.__file__,q);check(m.BUILD_VERSION in subprocess.check_output([sys.executable,str(q),'--version'],text=True),'renamed-file identity')
 print('FINAL',len(e.records),len(e.paths),len(e.roles),v,flush=True)
if __name__=='__main__':(controlled if sys.argv[-1]=='controlled' else ordinary)()
