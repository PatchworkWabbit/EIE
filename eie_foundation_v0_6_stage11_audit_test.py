#!/usr/bin/env python3
"""Audit tests. No target result is supplied to the ordinary explorer."""
import hashlib,json,pathlib,tempfile,ast
import eie_foundation_v0_6_stage11_audit as m
import eie_foundation_v0_6_stage10 as old

def ok(s):print('PASS',s,flush=True)
def build():
 e=m.Engine()
 for cmd in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable'):e.event(cmd,[])
 return e
def structure(e):return [m.structural_record(r) for r in e.records]
def frontier(e):return (dict(e.paths),e.ordered_units,e.ordered_turn,e.ordered_spine,e.ordered_stage,e.ordered_lane,len(e.archives['cycles']),len(e.archives['expression_visits']))
source=pathlib.Path(old.__file__);h=hashlib.sha256(source.read_bytes()).hexdigest()
new=pathlib.Path(m.__file__);tree=ast.parse(new.read_text())
for name in ('_turn_chain','_compose_directions','_observed_addition','_observe_splits','_consider_subtraction','_role_start','_role_finish','_role_next','observe_routes','divisions'):
 assert not any(isinstance(n,ast.FunctionDef) and n.name==name for n in ast.walk(tree)),name
print('SOURCE',json.dumps({'old_lines':len(source.read_text().splitlines()),'new_lines':len(new.read_text().splitlines()),'old_bytes':source.stat().st_size,'new_bytes':new.stat().st_size}),flush=True)
ok('named legacy procedures physically removed, not merely disabled')
e=build();e.event('ordered',[256]); kinds={r['data']['kind'] for r in e.archives['relations']};tr=e.archives['shape_trials'];stats={'records':len(e.records),'paths':len(e.paths),'cycles':len(e.archives['cycles']),'roles':list(e.roles),'relations':len(e.archives['relations']),'repeats':sum(r['data']['kind']=='repeat' for r in e.archives['relations']),'relation_kinds':sorted(kinds),'shapes':len(e.archives['shape_splits']),'slots':len(e.shape_slot_pool),'trials':len(tr),'trials_containing_role':sum(any(q in e.roles.values() for q in r['data'].get('shape_sources',[])) for r in tr),'role_applications':len(e.archives['role_applications']),**m.backlog_status(e)};print('AUTONOMOUS',json.dumps(stats),flush=True)
assert not kinds.intersection({'multiplication','division','inverse_split','remainder','approach','subtraction'})
assert {'repeat','addition','slot','cancellation'}.issubset(kinds)
assert set(e.roles.values()).issubset(e.address_source)
assert any(r['data']['segments']==list('S'*11) for r in e.archives['shape_splits'])
assert len(e.archives['orientations'])==4
assert all('inserted orientation' not in r['data'].get('method','') or r['data']['kind']=='slot' for r in e.archives['relations'])
for r in e.archives['shape_splits']:
 d=r['data'];assert ''.join(d['segments'])==e._existing(d['path'])['data']['recipe']
 assert [e._existing(q)['data']['recipe'] for q in d['shape_components']]==d['segments']
assert all(r['gid'] not in e.shape_by_witness and 'application_inputs' not in r['data'] for r in e.archives['shape_composites'])
ok('literal splits, repeated-block evidence and counter capacity retained; supplied inferred products absent; composite links observational')
assert m.replay(e.records).records==structure(e);ok('256-tick deterministic replay')
w=build();w.event('ordered',[128]);before=frontier(w);orig=w._one_path
def forbidden(*args):raise AssertionError('catchup generated path')
w._one_path=forbidden;w.event('catchup',[32]);w._one_path=orig;assert frontier(w)==before;ok('catchup processes work without new paths or frontier changes')
shape=next(r for r in w.archives['shape_splits'] if len(r['data']['shape_slots'])==5);slots=shape['data']['shape_slots'];p=w.paths['S'];role=w.roles['add']
for slot,ref in zip(slots,[p,role,p,role,p]):w.event('zero-bind',[slot,ref])
w.event('shape-evaluate',[shape['gid']]);trial=w.archives['shape_trials'][-1]['gid']
with tempfile.TemporaryDirectory() as tmp:
 path=str(pathlib.Path(tmp)/'stage11.json');m.save(w,path);r=m.load(path)
 assert r.records==w.records and r.nested_queue==w.nested_queue and r.zero_active==w.zero_active
 for kind in ('characters','discoveries'):
  db=m.witness_db(path,kind);row=db.execute('SELECT payload FROM witness WHERE gid=?',(trial,)).fetchone();assert json.loads(row[0])==w._existing(trial);db.close()
 ok('save/load preserves unfinished expression, bindings and both timestamp witness stores')
 w.event('catchup',[24]);r.event('catchup',[24]);assert structure(w)==structure(r) and frontier(w)==frontier(r)==before
 cand=[a for a in w.archives['nested_candidates'] if a['data']['nested_trial']==trial]
 assert any(a['data']['application_outputs']==[w.paths['SSS']] for a in cand)
 ok('manual nested addition uses retained literal same-ray witnesses; continuation matches')
 m.save(r,path);q=m.load(path);assert q.records==r.records
 ok('continued workspace saves and reopens')
# Retired public events fail before changing records.
for cmd,args in [('run',[4,1,1]),('explore',[4,1]),('slot',['S','I',1]),('want',['S'])]:
 count=len(w.records)
 try:w.event(cmd,args)
 except ValueError:pass
 else:raise AssertionError(cmd)
 assert len(w.records)==count
ok('legacy targeted entry points reject execution before mutation')
role=w.roles['multiply'];p=w.paths['SIS'];w.event('role-apply',[role,p,p]);assert m.canonical([role,[p,p]]) in w.shape_role_pending
ok('unsupported mixed product stays unresolved')
assert hashlib.sha256(source.read_bytes()).hexdigest()==h;ok('Stage 10 source unchanged')
print('DONE: structural cleanup only; role labels and same-ray interpretations remain supplied observer recognitions; no new traversal/optimizer policy or proof of generalisation.',flush=True)
