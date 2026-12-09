#!/usr/bin/env python3
"""Matched autonomous runs and actual archive-workspace integrity tests."""
import hashlib,json,pathlib,tempfile,time
from collections import deque,Counter
import eie_foundation_v0_6_stage26_fix9_parts as old
import eie_foundation_v0_6_stage27_fix9_mirror as new

def build(m,replay=False):
    e=m.Engine(replay=replay)
    for c in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable'):e.event(c,[])
    return e

def structural(e):return [new.structural_record(r) for r in e.records]
def frontier(e):return (e.ordered_units,e.ordered_turn,e.ordered_spine,e.ordered_stage,e.ordered_lane)
def ok(s):print('PASS',s,flush=True)
def metrics(e):
    return {'records':len(e.records),'paths':len(e.paths),'cycles':len(e.archives['cycles']),
       'roles':len(e.roles),'workspaces':len(e.archives.get('archive_workspaces',[])),
       'mirrors':len(e.archives.get('workspace_mirrors',[])),
       'executions':len(e.archives.get('workspace_executions',[])),
       'continuations':len(e.archives.get('workspace_continuations',[])),
       'role_operand_witnesses':sum(any(e._existing(q)['family']=='roles' for q in r['data']['core_inputs']+r['data']['core_outputs']) for r in e.archives['core_witnesses']),
       'execution_inputs':dict(Counter(e._existing(r['data']['workspace_input'])['family'] for r in e.archives.get('workspace_executions',[]))),
       'relations':dict(Counter(r['data']['kind'] for r in e.archives['relations']))}
p=pathlib.Path(old.__file__);h=hashlib.sha256(p.read_bytes()).hexdigest()
a=build(old,True);b=build(new)
for e in (a,b):e.event('ordered',[128])
print('BASELINE',json.dumps(metrics(a)),flush=True)
print('UPGRADE',json.dumps(metrics(b)),flush=True)
assert a.states==b.states and frontier(a)==frontier(b)
assert [r['data']['expanded_recipe'] for r in a.archives['cycles']]==[r['data']['expanded_recipe'] for r in b.archives['cycles']]
assert all(r['data']['command'] in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable','ordered') for r in b.archives['events'])
ok('128 autonomous ticks, identical master state map and frontier; no manual targets')
assert b.archives['workspace_executions'] and b.archives['workspace_continuations']
for r in b.archives['workspace_executions']:
    d=r['data'];w=b._existing(d['workspace_record']);wd=w['data'];p=b._existing(d['workspace_pattern']);pd=p['data'];source=d['workspace_input'];slot=d['workspace_slots'][0]
    assert w['family']=='archive_workspaces' and wd['workspace_actions']==b._existing(pd['core_first'])['data']['core_events']
    assert all(source!=b._existing(q)['data']['core_inputs'][0] for q in wd['workspace_evidence'])
    assert wd['workspace_slots']==b._existing(wd['workspace_capacity'])['data']['shape_slots']
    order=deque(wd['workspace_slots'])
    for q in wd['workspace_turn']:
        assert b._existing(q)['family']=='primitives' and b._existing(q)['data']['action']=='I';order.rotate(-1)
    assert list(order)==wd['workspace_slot_order'] and slot in order
    assert all(b._existing(q)['data']['action']=='S' for q in wd['workspace_step'])
    binding,ret,release=map(b._existing,d['workspace_actions'])
    assert [x['family'] for x in (binding,ret,release)]==['zero_bindings','zero_returns','zero_releases']
    assert binding['data']['source_record']==ret['data']['source_record']==source
    assert binding['gid']==ret['data']['binding_record']==release['data']['binding_record']
    assert binding['data']['slot_record']==ret['data']['slot_record']==release['data']['slot_record']==slot
    assert w['gid']<binding['gid']<ret['gid']<release['gid']<r['gid']
    m=b._existing(d['workspace_mirror']);md=m['data'];assert md['workspace_before']==md['workspace_after']==[]
    assert [(t['workspace_before'],t['workspace_after']) for t in md['transitions']]==[([],[binding['gid']]),([binding['gid']],[binding['gid']]),([binding['gid']],[])]
    assert b.shape_by_witness[r['gid']]==(d['workspace_role'],[source],[source])
    assert any(x['data']['source_record']==r['gid'] and x['data']['slot_record']==b.master_identity for x in b.archives['zero_returns'])
    print('LIVE',r['gid'],'role',d['workspace_role'],'source',source,b._existing(source)['family'],'effects',d['workspace_actions'],'slot',slot,flush=True)
ok('Fresh live effects, not historical result recall; actual turn ancestry, mirror and Z0 return verified')
assert any(b._existing(r['data']['workspace_input'])['family']=='roles' for r in b.archives['workspace_executions'])
assert metrics(b)['role_operand_witnesses']>0
ok('Role operands admitted to witness index and actually executed')
for r in b.archives['workspace_continuations']:
    d=r['data'];p=b._existing(d['workspace_parent']);pd=p['data'];assert len(pd['application_outputs'])>1 and pd['nested_after']==d['workspace_outputs']
    assert b._existing(d['workspace_capacity'])['data']['shape_slots']==d['workspace_slots']
    assert len(d['workspace_slots'])==len(d['workspace_outputs'])
    print('REOPEN',r['gid'],'outputs',d['workspace_outputs'],'slots',d['workspace_slots'],flush=True)
ok('Multiple-output reductions reopen matching earned slots')
assert new.replay(b.records).records==structural(b)
ok('Full deterministic replay of stamped 128-tick archive')
s=build(new);s.event('ordered',[16]);f=frontier(s);paths=dict(s.paths);s.event('catchup',[2]);assert f==frontier(s) and paths==s.paths
ok('Manual catchup preserves frontier and paths')
with tempfile.TemporaryDirectory() as td:
    path=str(pathlib.Path(td)/'archive.json');new.save(s,path);t=new.load(path);assert t.records==s.records
    g=s.archives['workspace_mirrors'][0]['gid']
    for k in ('characters','discoveries'):
        db=new.witness_db(path,k);row=db.execute('SELECT payload FROM witness WHERE gid=?',(g,)).fetchone();assert json.loads(row[0])==s._existing(g)
        owner=s.master_identity if k=='characters' else g
        assert db.execute('SELECT 1 FROM imprint WHERE owner=? AND event=?',(owner,g)).fetchone();db.close()
    s.event('ordered',[8]);t.event('ordered',[8]);assert structural(s)==structural(t)
ok('Bounded physical save/load, reciprocal mirror imprints, deterministic continuation')
assert hashlib.sha256(pathlib.Path(old.__file__).read_bytes()).hexdigest()==h
ok('Stage 26 unchanged')
print('LIMITS: Host dispatch is supplied and only implements observed association-return-release. Role data can be used as operands, but arbitrary role execution is not established. I witnesses order existing slots; linear relationship walker remains inherited; S witnesses recorded, not a learned general scheduler. Multi-output reductions can reopen earned capacity; further composition may remain pending. The inherited workspace scheduler and ray observer remain in place. No arbitrary Python execution. Fresh archive required. Physical persistence bounded.',flush=True)
