"""Stage 56 tests. Run beside Stage 55 and 56 engines. No user archive accessed."""
import importlib.util,tempfile,subprocess,sys,shutil
from pathlib import Path
base=Path(__file__).resolve().parent
def mod(name,filename):
 s=importlib.util.spec_from_file_location(name,base/filename);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
old=mod('stage55','eie_foundation_v0_6_stage55_recursive_merger.py');new=mod('stage56','eie_foundation_v0_6_stage56_local_pre_return.py')
commands=['zero-enable','zn-enable','role-enable','expression-enable','shape-enable','return-coverage','knowledge-connect','knowledge-reuse','resource-availability','slot-availability','character-links','immediate-sheet-expansion','closed-expression-enable','structural-execution-enable','closed-result-reuse-enable','archive-capacity-enable','recipe-roles-enable','coordinate-first-enable','universal-learning-enable','reciprocal-learning-enable','birth-inheritance-enable','constructor-enable','directional-spring-enable','shared-location-enable','typed-execution-enable','core-definitions-enable','operational-reuse-enable','recursive-splitter-enable']
def init(m):
 e=m.Engine()
 for c in commands:e.event(c,[])
 e.event('ordered',[8]);e.event('recursive-merger-enable',[]);return e

def check(e,r):
 d=r['data'];b=d['local_binding'];slot=d['local_owner'];anchor=d['local_anchor'];w=d['local_origin_witness'];ret=e.keys['zero_returns',str(b)];release=e.keys['zero_releases',str(b)]
 assert b<w<d['local_spring']<r['gid']<ret<release
 rd=e._existing(ret)['data'];assert rd['local_pre_return']==r['gid'] and rd['source_record']==anchor and rd['returned_paths']==[anchor]
 assert e._existing(b)['data']['slot_record']==slot and slot not in e.zero_active
 assert len(d['local_steps'])==len(d['local_tokens'])==len(d['local_paths'])
 assert set(d['local_steps']+d['local_paths']+[b,w,slot])<=new.references(r)
 previous=None;origin=e._existing(anchor)['data']['state'][0];turned=False
 for token,g,path in zip(d['local_tokens'],d['local_steps'],d['local_paths']):
  t=e._existing(g)['data'];action,prior,execution,before,after=e._shared_transition(path)
  assert action==('S' if turned and before[0]==origin else 'I')
  assert prior==anchor and t['spring_anchor']==anchor and t['spring_path']==path and t['spring_execution']==execution
  assert t['spring_binding']==b and t['spring_owner']==slot and t['spring_token']==token and t['spring_previous']==previous
  assert w<g<r['gid']<ret and (slot,path) in e.walk_edges
  anchor=path;previous=g;turned=action=='I'
 assert anchor==d['local_final_path']
 for q in d['local_shared_uses']:assert w<q<r['gid'] and e._existing(q)['data']['shared_owner']==slot
 shape=d['local_shape'];slots=e._existing(shape)['data']['shape_slots']
 for path in d['local_paths']:assert tuple(path if q==slot else 0 for q in slots) in e.shape_config_seen[shape]
 return sum(e._existing(g)['data']['kind']=='new local primitive transition' for g in d['local_steps'])

def select(e,tag):
 idx=next(i for i,x in enumerate(e.live_waiting) if x[3]==tag);e.live_waiting.rotate(-idx);e._workspace_live()

if __name__=='__main__':
 a=init(old);b=init(new);a.event('ordered',[8]);b.event('ordered',[8]);assert [old.structural_record(r) for r in a.records]==[new.structural_record(r) for r in b.records]
 print('PASS identical Stage 55 historical prefix',len(a.records),flush=True)
 b=init(new);b.event('local-pre-return-enable',[])
 for n in (8,8):
  b.event('ordered',[n]);print('ordinary',len(b.records),b.local_pre_return_view(),flush=True)
 assert b.archives['local_pre_return_uses'];count=sum(check(b,r) for r in b.archives['local_pre_return_uses']);assert count>0
 print('PASS ordinary same-binding local continuation; fresh primitive transitions',count,flush=True)
 assert len(b.core_definition_roles)==5 and b.operational_roles==set(b.roles.values())
 a.event('ordered',[8]);assert (a.ordered_spine,a.ordered_turn,a.ordered_units,a.ordered_stage)==(b.ordered_spine,b.ordered_turn,b.ordered_units,b.ordered_stage)
 print('PASS five core definitions, all earned role links and matched master progression',flush=True)
 new.replay(b.records);print('PASS deterministic ordinary replay',flush=True)
 # JSON + checkpoint test is separate from expensive SQLite imprint sync.
 with tempfile.TemporaryDirectory() as td:
  dst=Path(td)/'ordinary.json';new.stage3_save(b,str(dst));f=new.load(str(dst));assert f.records==b.records and f.local_pre_return_view()==b.local_pre_return_view()
  for r in f.archives['local_pre_return_uses']:check(f,r)
  del f
 print('PASS JSON checkpoint and ordinary local-use evidence reload (SQLite excluded)',flush=True)
 if '--full-persistence' in sys.argv:
  with tempfile.TemporaryDirectory() as td:
   src=Path(td)/'old.json';dst=Path(td)/'new.json';old.save(a,str(src));prior=src.read_bytes();c=new.load(str(src));assert c.records==a.records;c.event('local-pre-return-enable',[]);new.save(c,str(dst));f=new.load(str(dst));assert f.records==c.records and src.read_bytes()==prior
  print('PASS historical import and full archive save/reload',flush=True)
  with tempfile.TemporaryDirectory() as td:
   dst=Path(td)/'ordinary.json';new.save(b,str(dst));f=new.load(str(dst));assert f.records==b.records and f.local_pre_return_view()==b.local_pre_return_view()
   for r in f.archives['local_pre_return_uses']:check(f,r)
  print('PASS full ordinary archive including SQLite synchronization',flush=True)
 # Controlled fixtures: direct internal calls and selected live queue entries.
 shape=next(r['gid'] for r in b.archives['shape_splits'] if len(r['data']['shape_slots'])==2 and r['gid'] not in b.coordinate_contexts and not any(q in b.zero_active for q in r['data']['shape_slots']))
 for recipe in ('I','S','SS','ISS','IISS'):b.walk(recipe)
 whole=b.paths['IISS'];parts=(b.paths['I'],b.paths['ISS']);role=b.roles['split'];trial=b._shape_candidate(shape,[role,whole]);g=b._execute_recursive_split(whole,whole,parts,shape,trial,role,b.core_definition_roles[role]);rows=[r for r in b.archives['local_pre_return_uses'] if r['data']['local_origin_witness']==g];assert len(rows)==2
 for r in rows:check(b,r)
 print('PASS controlled split component continuation, two active owners',g,flush=True)
 for direction in new.DIRECTIONS:
  for action in ('I','S'):
   role=b.roles[action];recipe=next(r['data']['recipe'] for r in b.archives['paths'] if r['data']['state'][0]==direction)
   while recipe+'S' in b.paths:recipe+='S'
   anchor=b.walk(recipe+'S')[0];assert not b.shape_known_all.get(new.canonical([role,[anchor]]))
   trial=b._shape_candidate(shape,[role,anchor]);b._workspace_offer(shape,trial,(role,anchor),None,0,2,role,[anchor]);select(b,anchor)
   g=b.keys['operational_primitive_uses',new.canonical([role,anchor])];rows=[r for r in b.archives['local_pre_return_uses'] if r['data']['local_origin_witness']==g];assert len(rows)==1;check(b,rows[0])
   print('PASS controlled live',action,'starting',direction,'local record',rows[0]['gid'],flush=True)
 before=len(b.paths);prior=len(b.archives['local_pre_return_uses']);b.event('catchup',[4]);assert len(b.paths)==before and len(b.archives['local_pre_return_uses'])==prior
 print('PASS controlled backlog-only guard',flush=True)
 with tempfile.TemporaryDirectory() as td:
  dst=Path(td)/'renamed.py';shutil.copyfile(new.__file__,dst);assert new.BUILD_VERSION in subprocess.check_output([sys.executable,str(dst),'--version'],text=True)
 print('PASS renamed build identity',flush=True)
