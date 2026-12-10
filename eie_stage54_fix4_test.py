import importlib.util,sys,tempfile,shutil,subprocess
from pathlib import Path
base=Path(__file__).resolve().parent
def mod(name,filename):
 s=importlib.util.spec_from_file_location(name,base/filename);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
old=mod('old','eie_foundation_v0_6_stage53_operational_reuse.py');new=mod('new','eie_foundation_v0_6_stage54_recursive_splitter.py')
commands=['zero-enable','zn-enable','role-enable','expression-enable','shape-enable','return-coverage','knowledge-connect','knowledge-reuse','resource-availability','slot-availability','character-links','immediate-sheet-expansion','closed-expression-enable','structural-execution-enable','closed-result-reuse-enable','archive-capacity-enable','recipe-roles-enable','coordinate-first-enable','universal-learning-enable','reciprocal-learning-enable','birth-inheritance-enable','constructor-enable','directional-spring-enable','shared-location-enable','typed-execution-enable','core-definitions-enable','operational-reuse-enable']
def init(m):
 e=m.Engine()
 for c in commands:e.event(c,[])
 return e
def structural(m,e):return [m.structural_record(r) for r in e.records]
def validate_split(e,r):
 d=r['data'];p=e._existing(d['split_path'])['data'];parts=[e._existing(g)['data'] for g in d['split_parts']];assert ''.join(x['recipe'] for x in parts)==p['recipe'];assert all(len(x['recipe'])<len(p['recipe']) for x in parts)
 for slot,b,part in zip(d['shape_slots'],d['split_bindings'],d['split_parts']):
  ret=e.keys['zero_returns',str(b)];assert b<r['gid']<ret and e._existing(ret)['data']['source_record']==part and slot not in e.zero_active
 assert e.shape_by_witness[r['gid']]==(d['split_role'],[d['split_source']],d['split_parts'])
 assert set(d['split_executions'])<=new.references(r)
 for g in d['split_executions']:assert e._existing(g)['family']=='primitives'
def run_request(e,shape,source):
 role=e.roles['split'];seq=(role,source);trial=e._shape_candidate(shape,list(seq))
 item=next((x for x in e.nested_queue if x[1]==trial and x[2]==seq),None)
 if item is not None:
  while e.nested_queue[0]!=item:e.nested_queue.rotate(-1)
  e._nested_tick()
 else:e._workspace_offer(shape,trial,seq,None,0,2,role,[source])
 target=('recursive-path',source)
 for _ in range(len(e.live_waiting)):
  if e.live_waiting[0][3]==target:break
  e.live_waiting.rotate(-1)
 else:raise AssertionError('missing live split offer')
 before=len(e.archives['paths']);e._workspace_live();assert len(e.archives['paths'])==before
 return trial
if __name__=='__main__':
 a=init(old);b=init(new)
 a.event('ordered',[8]);b.event('ordered',[8]);assert structural(old,a)==structural(new,b)
 print('PASS exact Stage 53 historical replay prefix',len(a.records),flush=True)
 before=structural(new,b);b.event('recursive-splitter-enable',[]);assert structural(new,b)[:len(before)]==before
 for budget in (8,8):
  b.event('ordered',[budget]);print('ordinary',len(b.records),b.recursive_splitter_view(),flush=True)
 for r in b.archives['recursive_splitter_uses']:validate_split(b,r)
 assert len(b.core_definition_roles)==5 and b.operational_roles==set(b.roles.values())
 print('PASS five core definitions retained; all earned roles connected',flush=True)
 new.replay(b.records);print('PASS deterministic replay of ordinary slices',flush=True)
 with tempfile.TemporaryDirectory() as td:
  src=Path(td)/'old.json';dst=Path(td)/'new.json';old.save(a,str(src));prior=src.read_bytes();d=new.load(str(src));assert d.records==a.records;d.event('recursive-splitter-enable',[]);new.save(d,str(dst));f=new.load(str(dst));assert f.records==d.records and f.recursive_splitter_view()==d.recursive_splitter_view() and src.read_bytes()==prior
 print('PASS historical import and Stage 54 save/reload',flush=True)
 sh=next(r['gid'] for r in b.archives['shape_splits'] if len(r['data']['shape_slots'])==2 and (r['gid'] not in b.coordinate_contexts or r['gid'] in b.coordinate_ready) and not any(q in b.zero_active for q in r['data']['shape_slots']))
 role=b.roles['split'];whole,_=b.walk('IISS');child=b.paths['ISS'] if 'ISS' in b.paths else b.walk('ISS')[0];b.walk('SS');b.walk('S')
 t=run_request(b,sh,whole);x=b.keys['recursive_splitter_uses',new.canonical([whole,b.paths['I'],child])];validate_split(b,b._existing(x));print('PASS first live split IISS -> I | ISS',x,flush=True)
 cap=b._existing(x)['data']['split_capacity'];assert (role,child) in b.shape_config_seen[cap]
 print('PASS child returned to existing splitter frontier',flush=True)
 # Select the actual queued child configuration, then use the inherited
 # shape trial hook to consume it. Queue selection is a test fixture only.
 queue=b.shape_frontiers[cap];task=next(q for q in queue if q[0]==(role,child));queue.rotate(-queue.index(task));b.shape_trials_queue.rotate(-b.shape_trials_queue.index(cap));b._shape_trial();assert ('shape_trials',new.canonical([cap,[role,child]])) in b.keys
 t2=run_request(b,cap,child);x2=b.keys['recursive_splitter_uses',new.canonical([child,b.paths['I'],b.paths['SS']])];validate_split(b,b._existing(x2));assert x2>x
 print('PASS recursive child split ISS -> I | SS',x2,flush=True)
 for recipe in ('SS','IS','IIS','IIIS'):
  path=b.walk(recipe)[0];source=path;options=list(b._split_options(path));assert options
  if not all(('recursive_splitter_uses',new.canonical([source,*p])) in b.keys for p in options):run_request(b,sh,source)
  rows=[r for r in b.archives['recursive_splitter_uses'] if r['data']['split_source']==source];assert rows
  for r in rows:validate_split(b,r)
  print('PASS oriented witnessed path',recipe,b._existing(path)['data']['state'][0],flush=True)
 # Test alternative cuts, without creating any new paths in splitter.
 for _ in range(len(list(b._split_options(whole)))):
  if all(('recursive_splitter_uses',new.canonical([whole,*parts])) in b.keys for parts in b._split_options(whole)):break
  run_request(b,sh,whole)
 assert all(('recursive_splitter_uses',new.canonical([whole,*parts])) in b.keys for parts in b._split_options(whole))
 print('PASS all existing alternative literal cuts retained',flush=True)
 # A path with an absent independent suffix must not create that suffix.
 recipe='SIIIIISS';missing='IIIIISS';assert missing not in b.paths
 source=b.walk(recipe)[0];assert missing not in b.paths
 run_request(b,sh,source);assert missing not in b.paths and (role,source) in b.recursive_splitter_pending
 print('PASS absent suffix remains pending; no generated path',flush=True)
 with tempfile.TemporaryDirectory() as td:
  renamed=Path(td)/'renamed_engine.py';shutil.copyfile(new.__file__,renamed);assert new.BUILD_VERSION in subprocess.check_output([sys.executable,str(renamed),'--version'],text=True)
 print('PASS renamed build identity',flush=True)
