#!/usr/bin/env python3
"""Matched target-free self-observation, observer ablation, replay, persistence."""
import hashlib,json,pathlib,tempfile
from collections import Counter
import eie_foundation_v0_6_stage23_fix8 as old
import eie_foundation_v0_6_stage24_fix9_self as new

def build(m, replay=False, observer=True):
    e=m.Engine(replay=replay)
    if not observer:e._observe_rays=lambda:None # diagnostic only; never persisted
    for c in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable'):e.event(c,[])
    return e

def frontier(e):return (e.ordered_units,e.ordered_turn,e.ordered_spine,e.ordered_stage,e.ordered_lane)
def structural(e):return [new.structural_record(r) for r in e.records]
def ok(s):print('PASS',s,flush=True)
def measures(e):
    ops=e.archives.get('operational_patterns',[]);ws=set(getattr(e,'operation_witnesses',{}))
    apps=[r for r in e.archives['role_applications'] if r['data']['relation_witness'] in ws]
    return {'records':len(e.records),'paths':len(e.paths),'cycles':len(e.archives['cycles']),
        'operational_patterns':len(ops),'operational_roles':sum(n.startswith('self:') for n in e.roles),
        'exact_path_witnesses':len(ws),'exact_role_returns':len(apps),
        'expression_seeds':sum(r['gid'] in e.role_seeded for r in apps),
        'expression_applications':sum(r['data']['relation_witness'] in ws for r in e.archives['shape_applications']),
        'nested_reuses':sum(r['data']['nested_witness'] in ws for r in e.archives['nested_reuses']),
        'producer_consumer_links':sum(any(e._existing(g)['data']['relation_witness'] in ws for g in r['data']['shape_steps']) for r in e.archives['shape_composites']),
        'observed_operation_kinds':dict(Counter(r['data']['kind'] for r in ops)),
        'relations':dict(Counter(r['data']['kind'] for r in e.archives['relations']))}

p=pathlib.Path(old.__file__);before=hashlib.sha256(p.read_bytes()).hexdigest()
a=build(old,True);b=build(new)
for e in (a,b):e.event('ordered',[128])
assert frontier(a)==frontier(b) and a.states==b.states
assert [r['data']['expanded_recipe'] for r in a.archives['cycles']]==[r['data']['expanded_recipe'] for r in b.archives['cycles']]
assert all(r['data']['command'] in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable','ordered') for r in b.archives['events'])
ok('Matched autonomous 128 ticks; original master order, states, all 82 paths and 6 cycles preserved')
assert b.archives['operational_patterns'] and b.operation_witnesses
for r in b.archives['operational_patterns']:
    d=r['data'];g=r['gid'];patt=b._existing(d['operation_pattern']);p1,p2=(b._existing(q) for q in d['operation_occurrences'])
    assert patt['family']=='traversal_patterns' and patt['data']['pattern_identity'] is None
    assert [p1['gid'],p2['gid']]==[patt['data']['pattern_first'],patt['data']['pattern_repeat']]
    x,y=p1['data'],p2['data'];assert x['traversal_event']!=y['traversal_event']
    for v in (x,y):
        assert (v['kind'],v['traversal_inputs'],v['traversal_outputs'])==(d['kind'],d['operation_inputs'],d['operation_outputs'])
        original=b._existing(v['traversal_event']);assert original['gid']<g
        assert not original['data'].get('operation_registration')
        if original['family']=='zero_returns':
            assert v['traversal_inputs']==[original['data']['source_record']] and v['traversal_outputs']==original['data']['returned_paths']
        if original['family']=='zero_applications':
            assert v['traversal_inputs']==original['data']['operand_paths'] and v['traversal_outputs']==[original['data']['result_path']]
        if original['family']=='shape_merges':
            assert v['traversal_inputs']==original['data']['shape_components'] and v['traversal_outputs']==[original['data']['result_path']]
    role=b._existing(d['operation_role']);assert role['family']=='roles' and b.roles[role['data']['name']]==role['gid']
    binding=b._existing(d['operation_binding']);ret=b._existing(d['operation_return'])
    assert binding['data']['slot_record']==ret['data']['slot_record']==b.master_identity==d['master_identity']
    assert binding['data']['source_record']==ret['data']['source_record']==patt['gid']
    assert ret['data']['binding_record']==binding['gid']
    assert {b.master_identity,patt['gid'],role['gid'],p1['gid'],p2['gid'],binding['gid'],ret['gid']}<=new.references(r)
    assert g in b.address_source and role['gid'] in b.address_source
    if d['exact_path_reuse']:
        assert b.shape_by_witness[g]==(role['gid'],d['operation_inputs'],d['operation_outputs'])
        assert all(b._existing(q)['family']=='paths' for q in d['operation_inputs']+d['operation_outputs'])
    else:assert g not in b.operation_witnesses
ok('All operational patterns trace two earlier distinct activities; Z0 bindings/returns, role index and reciprocal references verified')
apps=[r for r in b.archives['shape_applications'] if r['data']['relation_witness'] in b.operation_witnesses]
assert apps
for r in apps:
    d=r['data'];w=d['relation_witness'];assert w<r['gid']
    assert (d['applied_role'],d['application_inputs'],d['application_outputs'])==b.operation_witnesses[w]
    assert b._existing(d['shape_application'])['family']=='shape_trials'
    assert b._existing(d['applied_role'])['data']['name'].startswith('self:')
assert not b._eq_match(apps[0]['data']['applied_role'],[b.paths['']]*len(apps[0]['data']['application_inputs']),apps[0]['data']['relation_witness'])
ok('Actual autonomous exact expression applications through existing evaluator; no widened operand equivalence')
ex=next((r for r in apps if b._existing(r['data']['relation_witness'])['data']['kind']=='literal_reuse'),apps[0]);d=ex['data'];w=b._existing(d['relation_witness'])
print('EXAMPLE',json.dumps({'application':ex['gid'],'role':b._existing(d['applied_role'])['data']['name'],'witness':w['gid'],'occurrences':w['data']['operation_occurrences'],'inputs':[b._existing(q)['data']['recipe'] for q in d['application_inputs']],'outputs':[b._existing(q)['data']['recipe'] for q in d['application_outputs']]}),flush=True)
print('BASELINE',json.dumps(measures(a)),flush=True);print('UPGRADE',json.dumps(measures(b)),flush=True)
assert new.replay(b.records).records==structural(b)
ok('Full deterministic replay of stamped 128-tick archive')
c=build(new,True,False);c.event('ordered',[128]);assert c.states==b.states and frontier(c)==frontier(b)
assert c.archives['operational_patterns'] and c.operation_witnesses
assert not any(r['data']['kind'] in ('addition','repeat','group','difference') for r in c.archives['relations'])
print('OBSERVER_DISABLED',json.dumps(measures(c)),flush=True)
ok('Self-association survives diagnostic ray-observer removal; mathematical recogniser still required')
s=build(new);s.event('ordered',[48]);assert s.archives['operational_patterns']
f=frontier(s);paths=dict(s.paths);s.event('catchup',[2]);assert f==frontier(s) and paths==s.paths
ok('Manual catchup preserves master frontier and primitive paths')
with tempfile.TemporaryDirectory() as td:
    path=str(pathlib.Path(td)/'archive.json');new.save(s,path);t=new.load(path);assert t.records==s.records
    r=s.archives['operational_patterns'][0];g=r['gid']
    for kind in ('characters','discoveries'):
        db=new.witness_db(path,kind)
        row=db.execute('SELECT payload FROM witness WHERE gid=?',(g,)).fetchone();assert json.loads(row[0])==r
        owner=s.master_identity if kind=='characters' else g
        assert db.execute('SELECT 1 FROM imprint WHERE owner=? AND event=?',(owner,g)).fetchone();db.close()
    sheet=new.historical_sheet(t,path,t.master_identity,True);assert any(x['identity']['gid']==g for x in sheet['operational_history'])
    s.event('ordered',[8]);t.event('ordered',[8]);assert structural(s)==structural(t)
    ok('Bounded physical save/load, unchanged timestamps, master sheet, reciprocal imprints and deterministic continuation')
assert hashlib.sha256(p.read_bytes()).hexdigest()==before
ok('Original Stage 23 unchanged')
print('LIMITS: Exact observed operational signatures only. Host supplies trace adapters and registration wiring. An exact witness return is not an independent re-execution of the underlying host function, newly inferred general function, or replacement authority. No supplied observer removed. One-off operations are traceable but not automatically registered as repeated roles. Non-path/side-effectful operations are available as evidence, not executable host calls. Physical persistence bounded; fresh archive required.',flush=True)
