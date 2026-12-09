#!/usr/bin/env python3
"""Independent tests. Explicit probes are not autonomous discoveries."""
import hashlib, pathlib, tempfile, json
import eie_foundation_v0_6_stage9 as m
import eie_foundation_v0_6_stage8 as previous

def ok(s): print('PASS',s,flush=True)
def build():
 e=m.Engine()
 for c in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable'):e.event(c,[])
 return e

def structures(e):return [m.structural_record(r) for r in e.records]

def inspect(e):
 last=None
 for a in e.archives['association_addresses']:
  d=a['data'];v=e._existing(d['orientation_visit']);c=e._existing(d['counter']);p=e._existing(d['counter_path']);plane=e._existing(d['origin_plane'])
  assert v['family']=='work' and v['data']['kind']=='orientation_visit' and v['data']['path']==p['gid']
  assert c['family']=='counter' and c['gid']<a['gid'];assert plane['family']=='plane' and plane['data']['state']==p['data']['state']
  assert d['previous_address']==last;assert d['source_record'] is None or d['source_record']<a['gid']
  if last is not None:assert e.address_successor[last]==a['gid']
  last=a['gid']
 assert e.archives['association_addresses'][0]['data']['source_record'] is None
 assert set(e._existing(a['data']['counter_path'])['data']['state'][0] for a in e.archives['association_addresses'])==set(m.DIRECTIONS)
 for r in e.archives['shape_trials']:
  d=r['data'];config=d.get('association_addresses')
  if config is None:continue
  assert [e.address_source[a] for a in config]==d['shape_sources']
  if d['parent_trial'] is None:assert all(a==e.address_first for a in config)
  else:
   parent=e._existing(d['parent_trial'])['data'];assert parent['shape_record']==d['shape_record']
   for q,a,b in zip(d['shape_slots'],parent['association_addresses'],config):assert b==(e.address_successor[a] if q==d['advanced_slot'] else a)
 for r in e.archives['relations']:
  d=r['data'];assert d.get('method') not in ('open operand concatenation, heading aligned to operand','returned Z0 recipe applied through independent root gap','supplied role interpreter; executed through S/I')
  if d['kind']=='slot':
   assert d['method']=='observed literal prefix/suffix; no inserted orientation'
   left,right=[e._existing(p)['data']['recipe'] for p in d['operand_paths']]
   assert left+right==e._existing(d['result_path'])['data']['recipe']
 for r in e.archives['zero_applications']:
  d=r['data'];w=e._existing(d['relation_witness']);assert w['gid']<r['gid'] and w['data']['result_path']==d['result_path'];assert d['root_gap']==w['data']['operand_paths'][1]
 assert not hasattr(e,'shape_digits')

source=pathlib.Path(previous.__file__);original_hash=hashlib.sha256(source.read_bytes()).hexdigest()
e=build();e.event('ordered',[256]);inspect(e)
assert all(r['data']['command'] in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable','ordered') for r in e.archives['events'])
assert any(r['data']['parent_trial'] is not None for r in e.archives['shape_trials'])
assert any(r['data']['segments']==list('S'*11) for r in e.archives['shape_splits'])
assert e.archives['zero_applications'] and e.archives['role_applications']
print('AUTONOMOUS',json.dumps({'records':len(e.records),'paths':len(e.paths),'cycles':len(e.archives['cycles']),'addresses':len(e.address_source),'shapes':len(e.archives['shape_splits']),'slots':len(e.shape_slot_pool),'trials':len(e.archives['shape_trials']),'advanced_trials':sum(r['data']['parent_trial'] is not None for r in e.archives['shape_trials']),'zero_applications':len(e.archives['zero_applications']),'role_applications':len(e.archives['role_applications']),'shape_applications':len(e.archives['shape_applications']),'pending_pairs':e.pending_pairs(),'unaddressed_sources':len(e.shape_source_queue)}),flush=True)
ok('all association advances cite actual oriented counter visits; eleven slots earned without a target')
ok('literal pair and Z0 return witnesses have no generated gap or inserted orientation')
assert m.replay(e.records).records==structures(e);ok('full autonomous archive replay')
original=e._one_path
def forbidden(*a):raise AssertionError('forced path generation')
e._one_path=forbidden;e._pair_tick();e._reuse_tick();e._one_path=original
ok('pair and return work cannot force a missing path')
shape=next(r for r in e.archives['shape_splits'] if r['data']['segments']==list('IIII'));slots=shape['data']['shape_slots']
for q in slots:e.event('zero-bind',[q,e.paths['I']])
e.event('shape-join',[shape['gid']]);assert any(r['data']['shape_record']==shape['gid'] and r['data']['expanded_recipe']=='IIII' and r['data']['kind'].startswith('observed literal') for r in e.archives['shape_merges'])
for q in slots:e.event('zero-release',[q])
ok('four I associations merge without additional turns')
role=e.roles['multiply'];p=e.paths['SIS'];before=len(e.archives['role_applications']);e.event('role-apply',[role,p,p]);assert len(e.archives['role_applications'])==before and m.canonical([role,[p,p]]) in e.shape_role_pending
ok('unsupported mixed-coordinate product remains unresolved')
# Exercise the transition hook using an injected waiting state, not autonomous discovery.
v=build();v.event('ordered',[128]);sh=v.archives['shape_splits'][0]['gid'];slots=v._existing(sh)['data']['shape_slots'];cfg=tuple(v.address_last for _ in slots)
v.shape_waiting.setdefault(v.address_last,[]).append((sh,cfg,slots[0],None));old=v.address_last
for _ in range(4):
 v.event('ordered',[16])
 if old in v.address_successor:break
assert old in v.address_successor and old not in v.shape_waiting
assert any(config[0]==v.address_successor[old] for config in v.shape_config_seen[sh]);ok('waiting successor resumes only after actual new orientation visit (injected test state)')
w=build();w.event('ordered',[96]);inspect(w)
with tempfile.TemporaryDirectory() as tmp:
 path=str(pathlib.Path(tmp)/'stage9.json');m.save(w,path);r=m.load(path);assert r.records==w.records
 assert r.address_successor==w.address_successor and r.shape_config_seen==w.shape_config_seen and r.shape_waiting==w.shape_waiting
 for kind in ('characters','discoveries'):
  db=m.witness_db(path,kind);row=db.execute('SELECT payload FROM witness WHERE gid=?',(w.archives['association_addresses'][0]['gid'],)).fetchone();assert json.loads(row[0])==w.archives['association_addresses'][0];db.close()
 w.event('ordered',[16]);r.event('ordered',[16]);assert structures(w)==structures(r)
 print('PERSISTENCE_RECORDS_AFTER_CONTINUATION',len(w.records),flush=True)
 ok('bounded save/reload preserves address frontier, exact timestamps and deterministic continuation')
assert hashlib.sha256(source.read_bytes()).hexdigest()==original_hash;ok('Stage 8 source unchanged')
print('DONE: tested wiring, not proof of independent distributivity or universal execution.',flush=True)
