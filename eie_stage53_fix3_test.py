import importlib.util,sys,tempfile,os,subprocess,shutil
from pathlib import Path
base=Path(__file__).resolve().parent
def mod(name,filename):
 s=importlib.util.spec_from_file_location(name,base/filename);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
old=mod('old','eie_foundation_v0_6_stage52_core_definitions.py');new=mod('new','eie_foundation_v0_6_stage53_operational_reuse.py')
commands=['zero-enable','zn-enable','role-enable','expression-enable','shape-enable','return-coverage','knowledge-connect','knowledge-reuse','resource-availability','slot-availability','character-links','immediate-sheet-expansion','closed-expression-enable','structural-execution-enable','closed-result-reuse-enable','archive-capacity-enable','recipe-roles-enable','coordinate-first-enable','universal-learning-enable','reciprocal-learning-enable','birth-inheritance-enable','constructor-enable','directional-spring-enable','shared-location-enable','typed-execution-enable','core-definitions-enable']
def init(m):
 e=m.Engine()
 for c in commands:e.event(c,[])
 return e
if __name__=='__main__':
 a=init(old);b=init(new)
 assert [old.structural_record(r) for r in a.records]==[new.structural_record(r) for r in b.records]
 print('PASS identical unactivated history',len(a.records),flush=True)
 b.event('operational-reuse-enable',[])
 for budget in (8,8,8):
  b.event('ordered',[budget]);print('ordinary',len(b.records),b.operational_reuse_view(),'shapes',len(b.archives['shape_splits']),'ready',b.coordinate_ready,flush=True)
  assert b.operational_roles==set(b.roles.values())
  for g in b.operational_coordinate_sources:
   d=b._existing(g)['data'];sh=d.get('coordinate_shape',d.get('shared_shape'));assert (sh,g) in b.walk_edges and (b.roles['split'],g) in b.walk_edges
 print('PASS roles and splitter coordinate sources',flush=True)
 print('coordinate source families', {f:sum(b._existing(g)['family']==f for g in b.operational_coordinate_sources) for f in ('coordinate_executions','shared_location_uses')},flush=True)
 new.replay(b.records);print('PASS deterministic replay',flush=True)
 a.event('ordered',[8]);c=init(new);c.event('operational-reuse-enable',[]);c.event('ordered',[8]);assert (a.ordered_spine,a.ordered_turn,a.ordered_units)==(c.ordered_spine,c.ordered_turn,c.ordered_units)
 print('PASS unchanged initial master progression',flush=True)
 with tempfile.TemporaryDirectory() as td:
  src=os.path.join(td,'old.json');dst=os.path.join(td,'new.json');old.save(a,src);prior=Path(src).read_bytes();d=new.load(src);assert d.records==a.records;d.event('operational-reuse-enable',[]);new.save(d,dst);f=new.load(dst);assert f.records==d.records and f.operational_reuse_view()==d.operational_reuse_view() and Path(src).read_bytes()==prior
  print('PASS historical archive and new save/reload',len(f.records),flush=True)
 shapes=[r for r in b.archives['shape_splits'] if len(r['data']['shape_slots'])>=2 and (r['gid'] not in b.coordinate_contexts or r['gid'] in b.coordinate_ready)]
 print('eligible shapes',len(shapes),flush=True)
 assert shapes
 sh=shapes[0]['gid'];width=len(shapes[0]['data']['shape_slots'])
 for direction in new.DIRECTIONS:
  for action in ('I','S'):
   role=b.roles[action]
   anchors=[r for r in b.archives['paths'] if r['data']['state'][0]==direction and r['data']['recipe']+action not in b.paths and not b.shape_known_all.get(new.canonical([role,[r['gid']]]))]
   if not anchors:
    # Controlled fixture: extend an actual oriented path with the existing
    # primitive until the selected transition has not been observed. This is
    # a test-only path, not an ordinary emergence claim.
    fixture=next(r for r in b.archives['paths'] if r['data']['state'][0]==direction)['data']['recipe']
    while fixture+'S' in b.paths:fixture+='S'
    fixture+='S';g,_=b.walk(fixture)
    assert fixture+action not in b.paths
    anchors=[b._existing(g)]
   anchor=anchors[0]['gid'];recipe=anchors[0]['data']['recipe']+action
   seq=[role,anchor]+[None]*(width-2)
   trial=b._shape_candidate(sh,seq)
   # Controlled admission and execution using actual existing resources.
   b._workspace_offer(sh,trial,tuple(seq),None,0,2,role,[anchor])
   assert (role,anchor) in b.live_wait_seen
   for _ in range(len(b.live_waiting)):
    item=b.live_waiting[0]
    if item[2:4]==(role,anchor):break
    b.live_waiting.rotate(-1)
   else:raise AssertionError('test offer not queued')
   if direction==new.DIRECTIONS[0] and action=='I':
    b.operational_catchup=True;b._workspace_live();b.operational_catchup=False
    assert recipe not in b.paths and any(item[2:4]==(role,anchor) for item in b.live_waiting)
    while b.live_waiting[0][2:4]!=(role,anchor):b.live_waiting.rotate(-1)
    print('PASS backlog-only mode defers a new primitive path',flush=True)
   b._workspace_live();assert recipe in b.paths
   x=b.keys['operational_primitive_uses',new.canonical([role,anchor])];d=b._existing(x)['data'];assert d['operation_path']==b.paths[recipe]
   ret=b.keys['zero_returns',str(d['operation_binding'])];assert x<ret;assert b._existing(ret)['data']['source_record']==d['operation_path'];assert d['operation_owner'] not in b.zero_active
   assert b.shape_by_witness[x]==(role,[anchor],[d['operation_path']])
   print('PASS controlled live',action,'on',anchors[0]['data']['state'],'->',d['state'],'witness',x,'return',ret,flush=True)
 with tempfile.TemporaryDirectory() as td:
  renamed=Path(td)/'renamed_engine.py';shutil.copyfile(new.__file__,renamed);assert new.BUILD_VERSION in subprocess.check_output([sys.executable,str(renamed),'--version'],text=True)
 print('PASS renamed build identity',flush=True)
