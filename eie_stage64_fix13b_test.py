"""Fix 13B ordinary admission test; no user archive."""
import importlib.util,hashlib,json,subprocess,sys,gc
from pathlib import Path
P=Path(__file__).resolve().parent
commands='zero-enable zn-enable role-enable expression-enable shape-enable return-coverage knowledge-connect knowledge-reuse resource-availability slot-availability character-links immediate-sheet-expansion closed-expression-enable structural-execution-enable closed-result-reuse-enable archive-capacity-enable recipe-roles-enable coordinate-first-enable universal-learning-enable reciprocal-learning-enable birth-inheritance-enable constructor-enable directional-spring-enable shared-location-enable typed-execution-enable core-definitions-enable operational-reuse-enable recursive-splitter-enable recursive-merger-enable local-pre-return-enable master-update-enable zn-inheritance-enable execution-recovery-enable'.split()
def module(name,file):
 s=importlib.util.spec_from_file_location(name,P/file);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def init(m):
 e=m.Engine()
 for c in commands:e.event(c,[])
 return e
def fp(e):
 h=hashlib.sha256()
 for r in e.records:h.update(m.canonical(m.structural_record(r)).encode()+b'\n')
 return h.hexdigest()
def check(ok,label):
 assert ok,label
 print('PASS',label,flush=True)
if __name__=='__main__':
 m=module('stage64','eie_foundation_v0_6_stage64_witnessed_operands.py');p=module('stage63','eie_foundation_v0_6_stage63_coordinate_readiness.py')
 a=init(m);b=init(p);a.event('ordered',[8]);b.event('ordered',[8]);check(fp(a)==fp(b),'Stage 63 historical equivalence at 8 units');del a,b;gc.collect()
 e=init(m);e.event('witnessed-operand-enable',[])
 for work in (8,16,24,32):
  e.event('ordered',[8]);print('SLICE',work,len(e.records),len(e.paths),json.dumps(e.operand_admission_view()),flush=True)
 def row(g):return e._existing(g)
 for r in e.archives['witnessed_operand_admissions']:
  d=r['data'];route=row(d['admission_route'])['data'];shape=row(d['admission_shape'])['data'];path=d['admission_path'];role=d['admission_role']
  assert route['route_path']==path and route['route_capacity']==d['admission_shape'] and row(path)['family']=='paths' and row(role)['family']=='roles'
  assert d['admission_edge']<r['gid'] and e.walk_edges[role,path]==d['admission_edge'] and (path,role) in e.walk_edges
  assert shape['shape_slots'][d['shape_sources'].index(path)]==d['admission_slot']
  assert ('shape_trials',m.canonical([d['admission_shape'],d['shape_sources']])) in e.keys
  assert all(row(g)['family']=='roles' for g in route['route_config'])
 check(bool(e.archives['witnessed_operand_admissions']),'earlier reciprocal witnesses, actual paths, original role-only routes and earned slots retained')
 uses=e.archives['operational_primitive_uses'];splits=e.archives['recursive_splitter_uses'];check(bool(uses) and bool(splits),'both live primitive and recursive splitter execute naturally')
 for r in uses:
  d=r['data'];anchor=row(d['operation_anchor'])['data'];target=row(d['operation_path'])['data'];ex=row(d['operation_execution'])['data'];role=row(d['operation_role'])['data']['name']
  assert target['parent']==d['operation_anchor'] and target['recipe']==anchor['recipe']+role and ex['before']==anchor['state'] and ex['after']==target['state'] and ex['action']==role
  print('PRIMITIVE',r['gid'],role,anchor['recipe'],target['recipe'],d['kind'],'admission',row(d['operation_trial'])['data'].get('operand_admission'),flush=True)
 for r in splits:
  d=r['data'];whole=row(d['split_path'])['data']['recipe'];parts=[row(g)['data']['recipe'] for g in d['split_parts']];assert ''.join(parts)==whole and all(parts)
  print('SPLIT',r['gid'],whole,parts,'admission',row(d['split_trial'])['data'].get('operand_admission'),flush=True)
 check(True,'primitive and literal split proof ancestry')
 check(len(e.core_definition_roles)==5 and e.operational_roles==set(e.roles.values()),'five foundational definitions and all earned role connections')
 a=m.emergence_audit(e);check(not a['failed'],'independent mathematical witness audit');print('AUDIT',json.dumps(a['counts']),json.dumps(a['relation_kinds']),flush=True)
 f=m.replay(e.records);check(fp(f)==fp(e),'deterministic replay of all ordinary records');del f;gc.collect()
 print('FINAL',len(e.records),'roles',len(e.roles),'ready contexts',len(e.coordinate_ready),'mergers',len(e.archives['recursive_merger_uses']),flush=True)
