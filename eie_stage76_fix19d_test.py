"""Stage 76 controlled component composition, and separate ordinary replay."""
from eie_stage75_fix19bc_test import start,fp,check,module
import sys,gc,subprocess,tempfile,shutil
from pathlib import Path
m=module('stage76','eie_foundation_v0_6_stage76_component_composition.py')
p=module('stage75base','eie_foundation_v0_6_stage75_mixed_shortcuts.py')
def boot(mod,enabled=True):
 e=start(mod,True)
 if enabled:e.event('component-composition-enable',[])
 return e

def xy(recipe):
 x=y=t=0
 for a in recipe:
  if a=='I':t=(t+1)%4
  else:
   dx,dy=((1,0),(0,1),(-1,0),(0,-1))[t];x+=dx;y+=dy
 return x,y,t

def verify(e):
 v=e.component_composition_view()
 for g in v['component_trials']:
  d=e._existing(g)['data'];a=e._existing(d['component_source_path'])['data'];b=e._existing(d['component_anchor'])['data'];assert a['execution']==d['component_source_execution'];assert a['recipe'][-1] in ('I','S');assert d['shape_sources'][:2]==[e.roles[a['recipe'][-1]],d['component_anchor']]
  assert e._existing(d['component_parent_trial'])['family']=='shape_trials'
 for g in v['completed_component_merges']:
  d=e._existing(g)['data'];r=''.join(e._existing(q)['data']['recipe'] for q in d['merge_paths']);assert e.paths[r]==d['merge_path'];assert all(t in e.sheet_local_returns[d['merge_parent']] for t in d['component_trials'])
 for g in v['executed_component_uses']:
  d=e._existing(g)['data'];a=e._existing(d['operation_anchor'])['data']['recipe'];b=e._existing(d['operation_path'])['data']['recipe'];assert b==a+e._existing(d['operation_role'])['data']['name']
 return v

def controlled():
 e=boot(m);e.event('ordered',[8]);
 # Actual earned multiply role and count path need to be present; use the
 # existing ray observer, not an injected operation or relation.
 e.walk('SS');e._drain_arrivals();e._shape_index_arrivals()
 assert 'multiply' in e.roles and 'add' in e.roles
 def compose(left,right,expect,addition=True):
  a,_=e.walk(left);b,_=e.walk(right);e._drain_arrivals();e._shape_index_arrivals()
  assert left+right not in e.paths
  shape=next(q for q,n in e._expression_compatible_shapes([a,b]) if n==2)
  trial=e._shape_candidate(shape,[a,b]);e._merger_offer(shape,trial,e.roles['merge'],[a,b]);join_key=m.canonical([e.roles['merge'],[a,b]])
  # Controlled queue selection, not ordinary discovery scheduling.
  for j in range(30):
   if ('recursive_merger_uses',join_key) in e.keys:break
   i=next((i for i,q in enumerate(e.live_waiting) if q[3]==('recursive-merge',(a,b))),None)
   assert i is not None;e.live_waiting.rotate(-i);e._workspace_live()
   for i,q in enumerate(e.live_waiting):
    if type(q[3]) is int and e._existing(q[1])['data'].get('component_parent_trial')==trial:
     e.live_waiting.rotate(-i);e._workspace_live();break
   e._shape_index_arrivals()
  else:raise AssertionError('join never completed')
  g=e.keys['recursive_merger_uses',join_key];d=e._existing(g)['data'];out=e._existing(d['merge_path'])['data'];assert out['recipe']==left+right;assert xy(out['recipe'])==expect;assert d.get('component_trials');assert all(e._existing(t)['data']['shape_record']!=shape for t in d['component_trials'])
  if addition:assert xy(out['recipe'])[:2]==tuple(x+y for x,y in zip(xy(left)[:2],xy(right)[:2]))
  e._shape_index_arrivals()
  rr=[r for r in e.archives['relations'] if r['data'].get('component_merge_witness')==g]
  if addition:assert any(r['data']['kind']=='addition' for r in rr)
  else:assert not rr
  for r in rr:
   info=e.shape_by_witness[r['gid']];assert info[2]==[d['merge_path']]
   assert r['gid'] in e.sheet_local_returns[g]
   print('INDEXED_ROLE',r['gid'],r['data']['kind'],info,flush=True)
  print('PASS controlled novel mixed-coordinate composition',xy(left),xy(right),'->',xy(out['recipe']),'merge',g,'parent',trial,'children',d['component_trials'],flush=True)
  return rr
 compose('SISIII','SSISIII',(3,2,0))
 rr=compose('SSISIII','SSISIII',(4,2,0))
 repeat=next(r for r in rr if r['data']['kind']=='repeat');assert e._shortcut_evidence(repeat['gid']) is not None
 print('PASS exact mixed repeated-block proof recognized for shortcut',repeat['gid'],flush=True)
 w=repeat['gid'];role,ins,outs=e.shape_by_witness[w];sources=[ins[0],role,ins[1]]
 options=[(q,n) for q,n in e._expression_compatible_shapes(sources) if n>=len(sources)]
 if not options:
  e._shape_compose();options=[(q,n) for q,n in e._expression_compatible_shapes(sources) if n>=len(sources)]
 if options:
  sh,n=options[0];seq=sources+[None]*(n-len(sources));trial=e._shape_candidate(sh,seq,emerged_function_witness=w,symbolic_needed_capacity=3)
  e._nested_match((sh,trial,tuple(seq),None,0,3,role,tuple(ins)),w,outs);e._shortcut_links()
  app=e.keys['shape_applications',m.canonical([sh,trial,w])];ad=e._existing(app)['data'];assert ad['application_inputs']==ins and ad['application_outputs']==outs
  print('PASS mixed repeat exact role reuse',trial,'application',app,'original proof',w,flush=True)
 else: print('PENDING mixed repeat symbolic reuse: no ready three-slot capacity in fixture',flush=True)
 compose('SIS','SISIII',(0,2,1),addition=False)
 print('PASS orientation-changing join not published as addition or multiplication',flush=True)
 print('CONTROLLED',verify(e),flush=True);audit=m.emergence_audit(e);assert not audit['failed'];print('AUDIT',audit['counts'],flush=True)

def ordinary():
 a=boot(m,False);b=boot(p,False);a.event('ordered',[8]);b.event('ordered',[8]);check(fp(m,a)==fp(p,b),'historical Stage 75 prefix');del a,b;gc.collect()
 e=boot(m)
 for n in (8,16,24,32):
  e.event('ordered',[8]);print('SLICE',n,len(e.records),'paths',len(e.paths),verify(e),flush=True)
 check(len(e.core_definition_roles)==5 and e.operational_roles==set(e.roles.values()),'all core definitions and earned role links')
 audit=m.emergence_audit(e);print('AUDIT',audit['counts'],flush=True);check(not audit['failed'],'independent mathematical proof audit')
 v=verify(e);f=m.replay(e.records);check(fp(m,f)==fp(m,e) and f.component_composition_view()==v,'full deterministic replay');del f;gc.collect()
 with tempfile.TemporaryDirectory() as td:
  q=Path(td)/'renamed.py';shutil.copyfile(m.__file__,q);check(m.BUILD_VERSION in subprocess.check_output([sys.executable,str(q),'--version'],text=True),'renamed-file identity')
 print('FINAL',len(e.records),len(e.paths),len(e.roles),v,flush=True)
if __name__=='__main__':
 (controlled if sys.argv[-1]=='controlled' else ordinary)()
