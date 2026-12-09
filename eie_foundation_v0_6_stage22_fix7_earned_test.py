#!/usr/bin/env python3
"""Fix 7 revision: actual I/S action-witness allowances and persistence checks."""
import hashlib,json,pathlib,tempfile,time
from collections import Counter
import eie_foundation_v0_6_stage22_fix7 as old
import eie_foundation_v0_6_stage22_fix7_earned as new

def build(m):
    e=m.Engine()
    for c in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable'):e.event(c,[])
    return e

def frontier(e):return e.ordered_units,e.ordered_turn,e.ordered_spine,e.ordered_stage,e.ordered_lane

def structural(e):return [new.structural_record(r) for r in e.records]

def ok(s):print('PASS',s,flush=True)

def metrics(e):
    b=new.backlog_status(e) if isinstance(e,new.Engine) else old.backlog_status(e)
    visits=[r for r in e.archives['work'] if r['data']['kind']=='orientation_visit']
    return {'records':len(e.records),'paths':len(e.paths),'cycles':len(e.archives['cycles']),'orientations':len(visits),'workspace_passes':b.get('counter_allowance_passes',len(visits)),'local_visits':len(e.archives['expression_visits']),'role_applications':len(e.archives['role_applications']),'equivalence_reuses':len(e.archives['equivalence_reuses']),'recursive_completed':b['recursive_completed'],'literal_candidates':len(e.archives['pattern_candidates']),'confirmed_literals':len(e.archives['pattern_confirmations']),'role_hypotheses':len(e.archives['provisional_expressions']),'role_resolutions':len(e.archives['provisional_resolutions']),'relation_backlog':b['relation_backlog'],'role_scan_backlog':b['role_scan_backlog'],'return_queue':b['return_queue'],'recursive_pending':b['recursive_pending'],'provisional_continuations':b['provisional_continuations']}

p=pathlib.Path(old.__file__);h=hashlib.sha256(p.read_bytes()).hexdigest()
a=build(old);b=build(new)
assert not b.archives['work_allowances']
assert "tokens=units or 'Z'" not in pathlib.Path(new.__file__).read_text()
ok('Genesis grants no fabricated work unit; old bootstrap code physically absent')
# Instrument actual base workspace calls, independently of allowance records.
base=new.Stage21Engine._workspace_pass
calls=Counter()
def observed(self,local_paths=False):
    if self is b:calls[(self.source_visit,local_paths)]+=1
    return base(self,local_paths)
new.Stage21Engine._workspace_pass=observed
try:
    for delta,t in ((32,32),(32,64),(64,128),(128,256)):
        a.event('ordered',[delta]);b.event('ordered',[delta])
        assert frontier(a)==frontier(b) and a.states==b.states
        print('MATCHED',t,json.dumps({'old':metrics(a),'new':metrics(b)}),flush=True)
finally:del new.Stage21Engine._workspace_pass
visits=[r for r in b.archives['work'] if r['data']['kind']=='orientation_visit']
allowances=b.archives['work_allowances'];assert len(visits)==len(allowances)
for v,r in zip(visits,allowances):
    d=r['data'];c=b._existing(d['allowance_counter']);path=b._existing(d['allowance_path']);units=c['data']['units']
    assert d['allowance_visit']==v['gid'] and d['allowance_master']==b.master_identity
    assert c['family']=='counter' and c['gid']<r['gid'] and v['gid']<r['gid']
    assert d['earned_units']==units and path['data']['recipe']==units.replace('1','S')
    ray=b._existing(d['allowance_ray']); action_paths=d['allowance_action_paths']; executions=d['allowance_action_executions']
    assert ray['gid']==v['data']['path'] and ray['data']['state']==v['data']['state']
    assert b._existing(d['allowance_orientation'])['data']['orientation']==ray['data']['state'][0]
    expected=units.replace('1','S') if units else ray['data']['recipe']
    assert d['earned_actions']==d['completed_tokens']==expected and calls[(v['gid'],True)]==len(expected)
    assert len(action_paths)==len(executions)==len(expected)
    for q,x,action in zip(action_paths,executions,expected):
        pr=b._existing(q); ex=b._existing(x); parent=b._existing(pr['data']['parent'])
        assert pr['family']=='paths' and pr['data']['action']==action and pr['data']['execution']==x
        assert ex['family']=='primitives' and ex['data']['action']==action
        assert ex['data']['before']==parent['data']['state'] and ex['data']['after']==pr['data']['state']
        assert q<r['gid'] and x<r['gid']
    assert set(action_paths+executions+[ray['gid'],d['allowance_orientation']])<=new.references(r)
    if units:assert all(b._existing(q)['data']['state'][0]==ray['data']['state'][0] for q in action_paths)
    assert v['data']['state'][1:]==list(b.states[b._existing(v['data']['path'])['data']['recipe']][1:])
    assert len(units)==sum(map(len,v['data']['state'][1:]))
    assert {c['gid'],v['gid'],path['gid'],b.master_identity}<=new.references(r)
assert sum(calls.values())==344 and len(allowances)==54
assert [(r['data']['earned_units'],r['data']['completed_tokens']) for r in allowances[:5]]==[('',''),('','I'),('','II'),('','III'),('1','S')]
print('GENESIS',json.dumps([{'ray':b._existing(r['data']['allowance_ray'])['data']['recipe'],'actions':r['data']['completed_tokens'],'path_witnesses':r['data']['allowance_action_paths']} for r in allowances[:5]]),flush=True)
assert {r['data']['state'][0] for r in visits}==set(new.DIRECTIONS)
assert [r['data']['expanded_recipe'] for r in a.archives['cycles']]==[r['data']['expanded_recipe'] for r in b.archives['cycles']]
assert all(r['data']['expanded_recipe'].endswith('IIII') for r in b.archives['cycles'])
assert all(r['data']['command'] in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable','ordered') for r in b.archives['events'])
ok('Every allowance backed by actual counter and orientation; observed base call count matches; all four orientations; same master cycles and S/I states; no manual targets')
assert new.replay(b.records).records==structural(b)
ok('Full 256-tick deterministic replay and integrity')
# Bounded persistence with actual counter above zero and pending work.
c=build(new);c.event('ordered',[64]);assert c.archives['work_allowances'][-1]['data']['earned_units']
before=dict(c.paths);f=frontier(c);rows=len(c.archives['work_allowances']);manual=[]
def manual_observed(self,local_paths=False):
    if self is c:manual.append(local_paths)
    return base(self,local_paths)
new.Stage21Engine._workspace_pass=manual_observed
try:c.event('catchup',[4])
finally:del new.Stage21Engine._workspace_pass
assert manual==[False]*4 and c.paths==before and frontier(c)==f and len(c.archives['work_allowances'])==rows
ok('Manual catchup 4 executes exactly four base passes; no new paths or frontier advancement')
with tempfile.TemporaryDirectory() as td:
    path=str(pathlib.Path(td)/'archive.json');new.save(c,path);d=new.load(path);assert c.records==d.records
    r=c.archives['work_allowances'][-1];g=r['gid']
    for kind in ('characters','discoveries'):
        db=new.witness_db(path,kind);row=db.execute('SELECT payload FROM witness WHERE gid=?',(g,)).fetchone();assert json.loads(row[0])==r
        owner=c.master_identity if kind=='characters' else g
        assert db.execute('SELECT 1 FROM imprint WHERE owner=? AND event=?',(owner,g)).fetchone();db.close()
    sheet=new.historical_sheet(d,path,c.master_identity,True);assert any(x['identity']['gid']==g for x in sheet['work_allowance_history'])
    c.event('ordered',[16]);d.event('ordered',[16]);assert structural(c)==structural(d)
    ok('Bounded physical save/load, original timestamps, reciprocal allowance imprints, master character sheet, identical continuation')
assert hashlib.sha256(p.read_bytes()).hexdigest()==h
ok('Original Stage 22 source unchanged')
print('LIMITS: user-authorised allowance policy, not learned optimisation. No bootstrap; at zero, actual I ancestry grants work; after S emerges, actual directional S ancestry grants work. Full-cycle closure does not grant a separate batch. Host executes existing workspace passes from literal action witnesses; earlier internal queues/limits unchanged. No wall-clock pause within an orientation batch. Larger work batches increase runtime/archive size; no guarantee of clearing backlog. Autonomous role resolutions remain zero. Physical persistence tested on bounded workload; fresh archive required.',flush=True)
