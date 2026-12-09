#!/usr/bin/env python3
import hashlib, pathlib, tempfile, json
import eie_foundation_v0_6_stage8 as m
import eie_foundation_v0_6_stage7 as old

def ok(s):print('PASS',s,flush=True)
def build():
 e=m.Engine()
 for c in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable'):e.event(c,[])
 return e

def release(e,slots):
 for q in slots:e.event('zero-release',[q])
def bind(e,slots,sources):
 for q,p in zip(slots,sources):e.event('zero-bind',[q,p])
def structures(e):return [m.structural_record(r) for r in e.records]

p=pathlib.Path(old.__file__);oldhash=hashlib.sha256(p.read_bytes()).hexdigest()
e=build();e.event('ordered',[256]);stats=m.role_status(e)
assert not any(r['data']['command'] in ('shape-split','shape-apply','role-apply','want','shape-join','shape-work') for r in e.archives['events'])
assert e.archives['shape_trials'] and e.archives['shape_merges'] and e.archives['role_applications']
for r in e.archives['shape_splits']:
 d=r['data'];p0=e._existing(d['path'])['data'];assert ''.join(d['segments'])==p0['recipe'];assert len(set(d['shape_slots']))==len(d['segments']);assert e._shape_spec(d['shape_witness']) is not None
for r in e.archives['shape_merges']:
 d=r['data'];p0=e._existing(d['result_path'])['data'];assert p0['recipe']==d['expanded_recipe']
 if d['kind'].startswith('observed literal'):
  assert d['expanded_recipe']==''.join(e._existing(q)['data']['recipe'] for q in d['shape_components']) and not d['turn_evidence']
assert all(r['data']['mode']=='exact existing witness' for r in e.archives['role_applications'])
assert not any(r['data'].get('method')=='supplied role interpreter; executed through S/I' for r in e.archives['relations'])
ok('fresh autonomous run; no supplied role recipe; all expansions have witnesses; observed merges insert no turns')
print('AUTONOMOUS_RECORDS',len(e.records));print('AUTONOMOUS_PATHS',len(e.paths));print('AUTONOMOUS_CYCLES',len(e.archives['cycles']));print('AUTONOMOUS_STATUS',json.dumps(stats,sort_keys=True))
shape11=next(r for r in e.archives['shape_splits'] if r['data']['segments']==list('S'*11));slots11=shape11['data']['shape_slots'];counter=e.counters['1'*11];assert counter<shape11['gid'];assert len(set(slots11))==11;assert all(e._existing(q)['family']=='zn' for q in slots11)
print('ELEVEN',json.dumps({'counter':counter,'expansion':shape11['data']['shape_witness'],'shape':shape11['gid'],'slots':slots11}));ok('eleven slots earned autonomously after counter and expansion; no fixed arity allocation')
shape=next(r for r in e.archives['shape_splits'] if r['data']['segments']==list('IIII'));slots=shape['data']['shape_slots'];bind(e,slots,[e.paths['I']]*4);e.event('shape-join',[shape['gid']]);release(e,slots)
r=next(r for r in e.archives['shape_merges'] if r['data']['shape_record']==shape['gid'] and r['data']['kind'].startswith('observed literal'))
assert r['data']['expanded_recipe']=='IIII' and r['data']['result_path']==e.paths['IIII'] and e._existing(r['data']['result_path'])['data']['state'][0]=='0+'
ok('four I associations return exactly IIII and oriented zero, not thirteen turns')
# Waiting merger does not create a new path or invent a completion.
long=next(q for q in sorted(e.paths,key=len,reverse=True) if q*4 not in e.paths);before=len(e.paths);bind(e,slots,[e.paths[long]]*4);e.event('shape-join',[shape['gid']]);release(e,slots)
assert long*4 in e.shape_unseen_joins and len(e.paths)==before;ok('unseen literal merger persists unresolved; no forced walk')
# Demonstrate that a pending join completes through ordinary branch progression.
# Choose an earned four-token combination whose concatenation is missing but short.
import itertools
opts=[q for q in e.paths if len(q)<=2]
choices=next((t for t in itertools.product(opts,repeat=4) if 2<=len(''.join(t))<=5 and ''.join(t) not in e.paths),None)
if choices:
 recipe=''.join(choices);bind(e,slots,[e.paths[q] for q in choices]);e.event('shape-join',[shape['gid']]);release(e,slots);assert recipe in e.shape_unseen_joins
 for _ in range(8):
  if recipe in e.paths:break
  e.event('ordered',[64])
 if recipe in e.paths:
  assert recipe not in e.shape_unseen_joins and any(r['data']['expanded_recipe']==recipe and r['data']['kind'].startswith('observed literal') for r in e.archives['shape_merges']);ok('pending join completed when ordinary exploration reached '+recipe)
 else: print('LIMIT pending short join not reached within test workload:',recipe)
# Reuse an actual existing product witness, not a generated answer.
prod=next(r for r in e.archives['relations'] if r['data']['kind']=='multiplication' and r['data']['operand_paths']==[e.paths['IS']]*2)
role=e.roles['multiply'];inputs=prod['data']['operand_paths'];bind(e,slots[:3],[role,*inputs]);e.event('shape-apply',[shape['gid'],*slots[:3]]);release(e,slots[:3]);assert any(r['data']['relation_witness']==prod['gid'] for r in e.archives['shape_applications']);assert m.coordinates(e._existing(prod['data']['result_path'])['data']['state'])==(-1,0);ok('earned directional multiplication is reused through ZN without interpreter')
# Arbitrary number of slots accepted; unknown transformation stays unresolved.
inputs=[e.paths['SIS']]*10;bind(e,slots11,[role,*inputs]);before=len(e.archives['shape_applications']);e.event('shape-apply',[shape11['gid'],*slots11]);release(e,slots11);assert len(e.archives['shape_applications'])==before and m.canonical([role,inputs]) in e.shape_pending_trials;ok('eleven-slot association accepts ten operands, stays unresolved without witness')
# Mixed multiplication is not assigned a result simply because representable.
inputs=[e.paths['SIS']]*2;bind(e,slots[:3],[role,*inputs]);before=len(e.archives['shape_applications']);e.event('shape-apply',[shape['gid'],*slots[:3]]);release(e,slots[:3]);assert len(e.archives['shape_applications'])==before and m.canonical([role,inputs]) in e.shape_pending_trials;ok('mixed product remains unresolved; no distributed multiplication helper')
# Test persistence separately on a bounded archive; the larger experiment's
# full witness save exceeded the initial execution limit.
v=build();v.event('ordered',[128]);small=next(r for r in v.archives['shape_splits'] if r['data']['segments']==list('IIII'));q=small['data']['shape_slots'];long=next(x for x in sorted(v.paths,key=len,reverse=True) if x*4 not in v.paths);bind(v,q,[v.paths[long]]*4);v.event('shape-join',[small['gid']]);release(v,q)
print('PERSISTENCE_RECORDS',len(v.records),flush=True)
with tempfile.TemporaryDirectory() as tmp:
 path=str(pathlib.Path(tmp)/'stage8.json');m.save(v,path);b=m.load(path);assert v.records==b.records;assert b.shape_unseen_joins==v.shape_unseen_joins and b.shape_digits==v.shape_digits and b.shape_pending_trials==v.shape_pending_trials
 for kind in ('characters','discoveries'):
  db=m.witness_db(path,kind);row=db.execute('SELECT payload FROM witness WHERE gid=?',(small['gid'],)).fetchone();assert json.loads(row[0])==small;db.close()
 v.event('ordered',[16]);b.event('ordered',[16]);assert structures(v)==structures(b);ok('bounded archive save/reload, exact timestamp witnesses, pending queues and deterministic continuation')
assert hashlib.sha256(p.read_bytes()).hexdigest()==oldhash;ok('original Stage 7 source unchanged')
print('DONE; structural tests passed; not a proof of independently emerged distributivity')
