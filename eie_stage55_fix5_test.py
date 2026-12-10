"""Stage 55 tests. Controlled fixtures are separate from event replay."""
import importlib.util,tempfile,subprocess,sys,shutil
from pathlib import Path
base=Path(__file__).resolve().parent
def mod(name,filename):
 s=importlib.util.spec_from_file_location(name,base/filename);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
old=mod('stage54','eie_foundation_v0_6_stage54_recursive_splitter.py');new=mod('stage55','eie_foundation_v0_6_stage55_recursive_merger.py')
commands=['zero-enable','zn-enable','role-enable','expression-enable','shape-enable','return-coverage','knowledge-connect','knowledge-reuse','resource-availability','slot-availability','character-links','immediate-sheet-expansion','closed-expression-enable','structural-execution-enable','closed-result-reuse-enable','archive-capacity-enable','recipe-roles-enable','coordinate-first-enable','universal-learning-enable','reciprocal-learning-enable','birth-inheritance-enable','constructor-enable','directional-spring-enable','shared-location-enable','typed-execution-enable','core-definitions-enable','operational-reuse-enable','recursive-splitter-enable']
def init(m):
 e=m.Engine()
 for c in commands:e.event(c,[])
 return e
def check(e,row):
 d=row['data'];p=e._existing(d['merge_path'])['data'];parts=[e._existing(q)['data'] for q in d['merge_paths']]
 assert ''.join(q['recipe'] for q in parts)==p['recipe']
 assert e._existing(d['merge_join'])['data']['result_path']==d['merge_path']
 assert e.shape_by_witness[row['gid']]==(d['merge_role'],d['merge_sources'],[d['merge_path']])
 assert set(d['merge_executions'])<=new.references(row)
 for slot,b in zip(d['shape_slots'],d['merge_bindings']):
  ret=e.keys['zero_returns',str(b)];assert b<row['gid']<ret and slot not in e.zero_active
  assert e._existing(ret)['data']['source_record']==d['merge_path']
 for q,chain in zip([*d['merge_paths'],d['merge_path']],d['merge_execution_chains']):assert chain==e._merge_chain(q)
def request(e,shape,trial,parts):
 role=e.roles['merge'];key=new.canonical([role,list(parts)])
 if ('recursive_merger_uses',key) in e.keys:return e.keys['recursive_merger_uses',key]
 e._merger_offer(shape,trial,role,parts);tag=('recursive-merge',tuple(parts))
 idx=next(i for i,x in enumerate(e.live_waiting) if x[3]==tag);e.live_waiting.rotate(-idx)
 n=len(e.archives['paths']);e._workspace_live();assert n==len(e.archives['paths'])
 return e.keys.get(('recursive_merger_uses',key))
if __name__=='__main__':
 a=init(old);b=init(new)
 a.event('ordered',[8]);b.event('ordered',[8]);assert [old.structural_record(r) for r in a.records]==[new.structural_record(r) for r in b.records]
 print('PASS identical Stage 54 historical prefix',len(a.records),flush=True)
 b.event('recursive-merger-enable',[])
 for n in (8,8):
  b.event('ordered',[n]);print('ordinary',len(b.records),b.recursive_merger_view(),flush=True)
 assert len(b.core_definition_roles)==5 and b.operational_roles==set(b.roles.values())
 for r in b.archives['recursive_merger_uses']:check(b,r)
 print('PASS five definitions retained, all earned roles connected',flush=True)
 new.replay(b.records);print('PASS deterministic ordinary replay',flush=True)
 with tempfile.TemporaryDirectory() as td:
  src=Path(td)/'old.json';dst=Path(td)/'new.json';old.save(a,str(src));prior=src.read_bytes();c=new.load(str(src));assert c.records==a.records;c.event('recursive-merger-enable',[]);new.save(c,str(dst));f=new.load(str(dst));assert f.records==c.records and src.read_bytes()==prior
 print('PASS historical import and save/reload',flush=True)
 with tempfile.TemporaryDirectory() as td:
  dst=Path(td)/'ordinary.json';new.save(b,str(dst));f=new.load(str(dst));assert f.records==b.records and f.recursive_merger_view()==b.recursive_merger_view()
  for row in f.archives['recursive_merger_uses']:check(f,row)
  del f
 print('PASS ordinary merger records and pending queue survive save/reload',flush=True)
 shape=next(r['gid'] for r in b.archives['shape_splits'] if len(r['data']['shape_slots'])==2 and (r['gid'] not in b.coordinate_contexts or r['gid'] in b.coordinate_ready) and not any(q in b.zero_active for q in r['data']['shape_slots']))
 for r in ('I','S','SS','IS','ISS','II','IIS','IIIS','III','IISS','SI','SIS','SSIS'):b.walk(r)
 trial=b._shape_candidate(shape,[b.paths['I'],b.paths['SS']]);role=b.roles['merge']
 split=b.roles['split'];parts=(b.paths['I'],b.paths['ISS']);whole=b.paths['IISS']
 g=b._execute_recursive_split(whole,whole,parts,shape,trial,split,b.core_definition_roles[split]);assert new.canonical([role,list(parts)]) in b.recursive_merger_pending or ('recursive_merger_uses',new.canonical([role,list(parts)])) in b.keys
 x=request(b,shape,trial,parts);assert x;check(b,b._existing(x));assert b._existing(x)['data']['merge_path']==whole
 print('PASS split automatically offers inverse merger; I | ISS -> IISS',g,x,flush=True)
 seq=(role,role,b.paths['I'],b.paths['S'],b.paths['S']);b._nested_enqueue(shape,trial,seq)
 idx=next(i for i,q in enumerate(b.nested_queue) if q[1]==trial and q[2]==seq);b.nested_queue.rotate(-idx);b._nested_tick()
 x=request(b,shape,trial,(b.paths['I'],b.paths['S']));assert x;check(b,b._existing(x))
 out=b._existing(x)['data']['merge_path'];assert out==b.paths['IS']
 reduced=(role,out,b.paths['S']);assert (trial,reduced) in b.nested_seen
 idx=next(i for i,q in enumerate(b.nested_queue) if q[1]==trial and q[2]==reduced);b.nested_queue.rotate(-idx);b._nested_tick()
 y=request(b,shape,trial,(out,b.paths['S']));assert y;check(b,b._existing(y));assert b._existing(y)['data']['merge_path']==b.paths['ISS']
 assert any(r['data']['nested_trial']==trial and r['data']['application_outputs']==[b.paths['ISS']] for r in b.archives['nested_candidates'])
 print('PASS nested merge I | S -> IS, IS | S -> ISS',x,y,flush=True)
 for left,right,whole in [('S','S','SS'),('I','S','IS'),('II','S','IIS'),('III','S','IIIS')]:
  g=request(b,shape,trial,(b.paths[left],b.paths[right]));assert g;check(b,b._existing(g));assert b._existing(g)['data']['merge_path']==b.paths[whole];print('PASS orientation',b._existing(b.paths[whole])['data']['state'][0],g,flush=True)
 left='SIIIIIS';right='IIS';whole=left+right;b.walk(left);assert whole not in b.paths
 parts=(b.paths[left],b.paths[right]);assert request(b,shape,trial,parts) is None;assert whole not in b.paths
 b.walk(whole);g=request(b,shape,trial,parts);assert g;check(b,b._existing(g));print('PASS missing whole remains pending; later independent arrival unlocks',g,flush=True)
 with tempfile.TemporaryDirectory() as td:
  dst=Path(td)/'renamed.py';shutil.copyfile(new.__file__,dst);assert new.BUILD_VERSION in subprocess.check_output([sys.executable,str(dst),'--version'],text=True)
 print('PASS renamed build identity',flush=True)
