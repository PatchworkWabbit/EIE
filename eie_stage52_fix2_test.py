import importlib.util,sys,tempfile,os,time,copy,subprocess,shutil
from pathlib import Path
base=Path(__file__).resolve().parent
def mod(name,filename):
 s=importlib.util.spec_from_file_location(name,base/filename);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
old=mod('old','eie_foundation_v0_6_stage51_execution_links.py');new=mod('new','eie_foundation_v0_6_stage52_core_definitions.py')
commands=['zero-enable','zn-enable','role-enable','expression-enable','shape-enable','return-coverage','knowledge-connect','knowledge-reuse','resource-availability','slot-availability','character-links','immediate-sheet-expansion','closed-expression-enable','structural-execution-enable','closed-result-reuse-enable','archive-capacity-enable','recipe-roles-enable','coordinate-first-enable','universal-learning-enable','reciprocal-learning-enable','birth-inheritance-enable','constructor-enable','directional-spring-enable','shared-location-enable','typed-execution-enable']
def init(m):
 e=m.Engine()
 for c in commands:e.event(c,[])
 return e
a=init(old);b=init(new)
assert [old.structural_record(r) for r in a.records]==[new.structural_record(r) for r in b.records]
print('PASS identical unactivated genesis,',len(a.records),'records',flush=True)
root=b.constructor_address;snapshot=copy.deepcopy(b._existing(root));before=copy.deepcopy(b.records)
b.event('core-definitions-enable',[])
assert b.records[:len(before)]==before and b._existing(root)==snapshot
v=b.core_definition_view();assert v['definitions']['S']['status']=='not earned';assert all(v['definitions'][n]['status']=='connected' for n in ['I','split','merge','full_turn'])
print('PASS activation links existing definitions without rewriting history; S not fabricated',flush=True)
b.event('ordered',[8]);v=b.core_definition_view();print('Stage52',len(b.records),'records',len(v['observed_function_addresses']),'functions',v['definitions'],flush=True)
assert all(x['status']=='connected' and x['constructor_link'] and x['witness_link'] for x in v['definitions'].values())
assert b._existing(root)==snapshot
for row in b.archives['core_observations']+b.archives['core_patterns']:
 g=row['gid'];f=row['data']['core_function'];assert (g,f) in b.walk_edges and (f,root) in b.walk_edges
for g,w in b.core_definition_roles.items():assert (root,g) in b.walk_edges and (g,w) in b.walk_edges
print('PASS late S, all five definitions and function/observation/pattern links',flush=True)
new.replay(b.records);print('PASS deterministic replay',flush=True)
# verify old post-exploration archive imports and late activation without rewriting
# 8 steps yields modest archive sizes for tests
a.event('ordered',[8]);assert (a.constructor_address,a.roles['S']) not in a.walk_edges
assert list(a.paths)==list(b.paths) and a.states==b.states
print('PASS identical I/S path order and placements for first ordinary work slice',flush=True)
with tempfile.TemporaryDirectory() as td:
 src=os.path.join(td,'stage51.json');dst=os.path.join(td,'stage52.json')
 old.save(a,src);prior=Path(src).read_bytes();c=new.load(src);assert c.records==a.records
 c.event('core-definitions-enable',[]);assert c.records[:len(a.records)]==a.records;assert all(x['status']=='connected' for x in c.core_definition_view()['definitions'].values())
 new.save(c,dst);d=new.load(dst);assert d.records==c.records;assert d.core_definition_view()==c.core_definition_view();assert Path(src).read_bytes()==prior
 print('PASS Stage51 saved archive read, Stage52 activation, save/reload, source JSON unchanged:',len(d.records),'records',flush=True)
 print('archive size',os.path.getsize(dst),flush=True)
b.event('ordered',[8]);new.replay(b.records)
assert all(x['status']=='connected' for x in b.core_definition_view()['definitions'].values())
print('PASS second ordinary exploration slice and replay:',len(b.records),'records,',len(b.core_definition_functions),'functions',flush=True)
with tempfile.TemporaryDirectory() as td:
 renamed=Path(td)/'renamed_engine.py';shutil.copyfile(new.__file__,renamed)
 assert new.BUILD_VERSION in subprocess.check_output([sys.executable,str(renamed),'--version'],text=True)
 print('PASS renamed source reports correct build and archive version',flush=True)
print('PASS all tests',flush=True)
