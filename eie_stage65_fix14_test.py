"""Fix 14 isolated tests; controlled fixtures are not ordinary discovery events."""
import importlib.util, hashlib, json, tempfile, subprocess, sys, gc, shutil
from pathlib import Path
P=Path(__file__).resolve().parent
commands='zero-enable zn-enable role-enable expression-enable shape-enable return-coverage knowledge-connect knowledge-reuse resource-availability slot-availability character-links immediate-sheet-expansion closed-expression-enable structural-execution-enable closed-result-reuse-enable archive-capacity-enable recipe-roles-enable coordinate-first-enable universal-learning-enable reciprocal-learning-enable birth-inheritance-enable constructor-enable directional-spring-enable shared-location-enable typed-execution-enable core-definitions-enable operational-reuse-enable recursive-splitter-enable recursive-merger-enable local-pre-return-enable master-update-enable zn-inheritance-enable execution-recovery-enable witnessed-operand-enable'.split()
def module(name,file):
 s=importlib.util.spec_from_file_location(name,P/file);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def init(m,enabled=False):
 e=m.Engine()
 for c in commands:e.event(c,[])
 if enabled:e.event('unassigned-slots-enable',[])
 return e
def fp(m,e):
 h=hashlib.sha256()
 for r in e.records:h.update(m.canonical(m.structural_record(r)).encode()+b'\n')
 return h.hexdigest()
def check(ok,label):
 assert ok,label
 print('PASS',label,flush=True)
if __name__=='__main__':
 m=module('stage65','eie_foundation_v0_6_stage65_unassigned_slots.py');p=module('stage64','eie_foundation_v0_6_stage64_witnessed_operands.py')
 a=init(m);b=init(p);a.event('ordered',[8]);b.event('ordered',[8]);check(fp(m,a)==fp(p,b),'historical Stage 64 structural equivalence (8 units)');del a,b;gc.collect()
 e=init(m,True)
 for work in (8,16,24,32):
  e.event('ordered',[8]);print('SLICE',work,len(e.records),len(e.paths),json.dumps(e.holder_view()),flush=True)
  if work==8:
   with tempfile.TemporaryDirectory() as td:
    path=str(Path(td)/'archive.json');m.write_atomic(path,{'version':m.VERSION,'count':len(e.records),'head':e.records[-1]['hash'],'records':e.records});m.write_atomic(path+'.head.json',m.checkpoint(e.records));reloaded=m.load(path)
    check(reloaded.records==e.records and reloaded.holder_view()==e.holder_view(),'8-unit JSON/checkpoint exact reload and holder view');del reloaded
 def row(g):return e._existing(g)
 trials=[r for r in e.archives['shape_trials'] if 'holder_states' in r['data']]
 for r in trials:
  d=r['data'];assert len(d['shape_slots'])==len(set(d['shape_slots']))==len(d['shape_sources']);assert d['holder_states']==['u' if x is None else 'bound' for x in d['shape_sources']]
 check(any('u' in r['data']['holder_states'] for r in trials),'natural partial trial retains explicit u positions')
 lifecycle=[r for r in e.archives['zero_bindings'] if r['data'].get('holder_before')=='u'];releases=returns=transformed=0
 for r in lifecycle:
  d=r['data'];assert d['holder_after']=='bound' and d['source_record']>0
  g=e.keys.get(('zero_releases',str(r['gid'])))
  if g:
   q=row(g)['data'];assert q['slot_record']==d['slot_record'] and q['holder_before']=='bound' and q['holder_after']=='u';releases+=1
  g=e.keys.get(('zero_returns',str(r['gid'])))
  if g:
   q=row(g)['data'];assert q['slot_record']==d['slot_record'] and q['holder_state']=='bound' and q['binding_record']==r['gid'] and q['source_record']>0;returns+=1
   transformed+=q['source_record']!=d['source_record']
 check(bool(lifecycle) and releases>0 and returns>0,'natural bind, return and release preserve holder/source identities')
 print('LIFECYCLE',len(lifecycle),'returns',returns,'releases',releases,'transformed returns',transformed,flush=True)
 check(len(e.core_definition_roles)==5 and e.operational_roles==set(e.roles.values()),'five core definitions and all earned role connections retained')
 check(bool(e.archives['operational_primitive_uses']) and bool(e.archives['recursive_splitter_uses']),'previous live primitive and recursive splitter routes still execute naturally')
 audit=m.emergence_audit(e);check(not audit['failed'],'independent mathematical proof audit');print('AUDIT',json.dumps(audit['counts']),flush=True)
 f=m.replay(e.records);check(fp(m,f)==fp(m,e) and f.holder_view()==e.holder_view(),'complete ordinary replay and reconstructed holder state');del f;gc.collect()
 before=fp(m,e);view=e.holder_view();shape=next(g for g in view['five_slot_shapes'] if all(q not in e.zero_active for q in row(g)['data']['shape_slots']) and (g not in e.coordinate_contexts or g in e.coordinate_ready));slots=row(shape)['data']['shape_slots']
 check(len(slots)==5 and len(set(slots))==5 and all(e.holder_state(q)['state']=='u' for q in slots),'five distinct existing earned holders initially free');check(fp(m,e)==before,'read-only holder diagnostics')
 root=e.paths[''];relation=e.archives['relations'][0]['gid'];resources=[root,e.roles['I'],e.paths['I'],relation,e.roles['split']];old={q:row(q).copy() for q in slots}
 for slot,resource in zip(slots,resources):
  binding=e._associate(slot,resource,association_family=row(resource)['family'],shape_record=shape)
  state=e.holder_state(slot);assert state['state']=='bound' and state['source']==resource and state['binding']==binding
  assert all(e.holder_state(q)['state']==('bound' if q in e.zero_active else 'u') for q in slots)
  if slot==slots[0]:
   assert row(resource)['data']['recipe']=='' and state['source']==root and root!=0
   try:e._associate(slot,e.roles['S'])
   except ValueError:pass
   else:raise AssertionError('overwrote active binding')
  e._return_zero(slot,binding,resource,[resource] if row(resource)['family']=='paths' else [],'controlled holder lifecycle');e._release_zero(slot)
  assert e.holder_state(slot)['state']=='u'
 check(True,'controlled all five positions bind/return/release path, role or relation; actual zero is bound, active overwrite rejected')
 q=slots[0];binding=e._associate(q,e.roles['S'],association_family='roles',shape_record=shape);e._return_zero(q,binding,e.roles['S'],[],'controlled second holder assignment');e._release_zero(q)
 h=e.holder_state(q,True)['history'];assert any(x['source']==root for x in h) and any(x['source']==e.roles['S'] for x in h) and all(row(q)==old[q] for q in slots)
 check(True,'same holder rebound, historical records unchanged')
 trial=e._shape_candidate(shape,['u',e.roles['I'],None,0,root]);d=row(trial)['data'];assert d['shape_sources']==[None,e.roles['I'],None,None,root] and d['holder_states']==['u','bound','u','u','bound'];assert all(e.holder_state(q)['state']=='u' for q in slots)
 check(True,'controlled partial five-position trial normalizes u/None/blank-address without treating the root zero path as blank')
 with tempfile.TemporaryDirectory() as td:
  path=Path(td)/'renamed.py';shutil.copyfile(m.__file__,path);check(m.BUILD_VERSION in subprocess.check_output([sys.executable,str(path),'--version'],text=True),'renamed file identity')
 print('CONTROLLED SHAPE',shape,'slots',slots,'partial trial',trial,flush=True)
