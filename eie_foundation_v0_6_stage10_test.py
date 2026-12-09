#!/usr/bin/env python3
"""Stage 10 wiring tests; manual probes are not autonomous discoveries."""
import json, pathlib, tempfile, hashlib
import eie_foundation_v0_6_stage10 as m
import eie_foundation_v0_6_stage9 as old

def ok(s):print('PASS',s,flush=True)
def build():
 e=m.Engine()
 for cmd in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable'):e.event(cmd,[])
 return e

def structural(e):return [m.structural_record(r) for r in e.records]
def frontier(e):return (dict(e.paths),e.ordered_units,e.ordered_turn,e.ordered_spine,e.ordered_stage,e.ordered_lane,len(e.archives['cycles']),len(e.archives['expression_visits']))
source=pathlib.Path(old.__file__);h=hashlib.sha256(source.read_bytes()).hexdigest()
e=build();e.event('ordered',[256]);print('AUTONOMOUS',json.dumps({'records':len(e.records),'paths':len(e.paths),'cycles':len(e.archives['cycles']),'roles':len(e.roles),'role_applications':len(e.archives['role_applications']),'shapes':len(e.archives['shape_splits']),'slots':len(e.shape_slot_pool),'trials':len(e.archives['shape_trials']),**m.backlog_status(e)}),flush=True)
assert set(e.roles.values()).issubset(e.address_source);assert not e.shape_source_queue and not e.archives['association_addresses'];assert e.role_credit==0 and e.expression_credit==0
assert any(r['data']['segments']==list('S'*11) for r in e.archives['shape_splits']);assert e.archives['expression_visits']
ok('all recorded roles directly available; no admission gate; eleven earned slots; old 1:8 quotas bypassed')
assert m.replay(e.records).records==structural(e);ok('autonomous full deterministic replay')
w=build();w.event('ordered',[128]);before=frontier(w);stats=m.backlog_status(w);original=w._one_path
def forbidden(*args):raise AssertionError('catchup attempted path execution')
w._one_path=forbidden;w.event('catchup',[32]);w._one_path=original
assert frontier(w)==before;after=m.backlog_status(w);assert after['ready_literal_pairs']<stats['ready_literal_pairs'];assert after['unaddressed_sources']==0
print('CATCHUP_BEFORE',json.dumps(stats),flush=True);print('CATCHUP_AFTER',json.dumps(after),flush=True);ok('32 catchup passes; no new paths or counter movement; ready pairs processed')
shape=next(r for r in w.archives['shape_splits'] if len(r['data']['shape_slots'])==5);slots=shape['data']['shape_slots'];p=w.paths['S'];role=w.roles['add']
for slot,ref in zip(slots,[p,role,p,role,p]):w.event('zero-bind',[slot,ref])
w.event('shape-evaluate',[shape['gid']]);trial=w.archives['shape_trials'][-1]['gid'];assert w.nested_queue
with tempfile.TemporaryDirectory() as tmp:
 path=str(pathlib.Path(tmp)/'stage10.json');m.save(w,path);r=m.load(path)
 assert r.records==w.records and r.nested_queue==w.nested_queue and r.zero_active==w.zero_active and r.shape_config_seen==w.shape_config_seen and r.address_successor==w.address_successor
 for kind in ('characters','discoveries'):
  db=m.witness_db(path,kind);row=db.execute('SELECT payload FROM witness WHERE gid=?',(trial,)).fetchone();assert json.loads(row[0])==w._existing(trial);db.close()
 ok('save/load preserves pending nested trial, bindings, timestamps, frontier and both witness copies')
 w.event('catchup',[24]);r.event('catchup',[24]);assert structural(w)==structural(r) and frontier(w)==frontier(r)==before
 rows=[a for a in w.archives['nested_reuses'] if a['data']['nested_trial']==trial];assert rows
 candidates=[a for a in w.archives['nested_candidates'] if a['data']['nested_trial']==trial];assert any(a['data']['application_outputs']==[w.paths['SSS']] for a in candidates)
 assert all(a['data']['nested_witness']<a['gid'] for a in rows);assert all(q in w.zero_active for q in slots)
 print('MANUAL_NESTED',json.dumps({'trial':trial,'edges':len(rows),'completed_candidates':len(candidates),'result_recipe':'SSS','records_after_continuation':len(w.records)}),flush=True)
 ok('manual 1+1+1 resolved using existing addition witnesses; no new path; same continuation after reload')
 m.save(r,path);q=m.load(path);assert q.records==r.records and q.nested_queue==r.nested_queue
 ok('continuation saved and reopened without record changes')
assert hashlib.sha256(source.read_bytes()).hexdigest()==h;ok('Stage 9 source preserved')
product=w.roles['multiply'];a=w.paths['SIS'];w.event('role-apply',[product,a,a]);assert m.canonical([product,[a,a]]) in w.shape_role_pending
ok('unsupported mixed product remains unresolved')
print('DONE: no proof of independent multiplication or arbitrary nested algebra; old observer interpretations remain.',flush=True)
