#!/usr/bin/env python3
"""Stage 28 matched autonomous routes and persistence tests."""
import hashlib,json,pathlib,tempfile
from collections import Counter,deque
import eie_foundation_v0_6_stage27_fix9_mirror as old
import eie_foundation_v0_6_stage28_fix9_routes as new
COMMANDS=('zero-enable','zn-enable','role-enable','expression-enable','shape-enable')
def build(m,replay=False):
    e=m.Engine(replay=replay)
    for cmd in COMMANDS:e.event(cmd,[])
    return e
def ok(s):print('PASS',s,flush=True)
def structural(e):return [new.structural_record(r) for r in e.records]
def frontier(e):return e.ordered_units,e.ordered_turn,e.ordered_spine,e.ordered_stage,e.ordered_lane
def metrics(e):
    live=e.archives['workspace_executions'];routes=e.archives.get('workspace_routes',[])
    return dict(records=len(e.records),paths=len(e.paths),cycles=len(e.archives['cycles']),live=len(live),self_runs=sum(r['data']['workspace_role']==r['data']['workspace_input'] for r in live),distinct=sum(r['data']['workspace_role']!=r['data']['workspace_input'] for r in live),distinct_both_lifecycle_roles=sum(r['data']['workspace_role']!=r['data']['workspace_input'] and r['data']['workspace_input'] in e.live_lifecycle for r in live),routes=dict(Counter(r['data']['route_mode'] for r in routes)),mixed_routes=sum('I' in e._existing(r['data']['route_path'])['data']['recipe'] and 'S' in e._existing(r['data']['route_path'])['data']['recipe'] for r in routes),open_slots_distinct=sum(r['data']['route_mode']=='open-slots' and len(set(r['data']['route_config']))>1 for r in routes),open_slots_multiple_lifecycle_roles=sum(r['data']['route_mode']=='open-slots' and len(set(r['data']['route_config'])&set(e.live_lifecycle))>=2 for r in routes),live_witness_multi_reductions=sum(len(r['data']['nested_before'])>=3 and e._existing(r['data']['nested_witness'])['family']=='workspace_executions' for r in e.archives['nested_reuses']),pending_routes=len(getattr(e,'route_pending',[])),walker_pending=sum(len(q) for q in e.walk_expanders.values()))
def audit(e):
    returns={r['data']['source_record'] for r in e.archives['zero_returns'] if r['data']['slot_record']==e.master_identity}
    for r in e.archives['workspace_routes']:
        d=r['data'];path=e._existing(d['route_path']);slots=e._existing(d['route_capacity'])['data']['shape_slots'];order=deque(slots);roster=d['route_role_pool'];ring=deque(roster)
        assert all(e._existing(q)['family']=='roles' and q<r['gid'] for q in roster)
        while ring[0]!=d['route_anchor']:ring.rotate(-1)
        actions=[];cursor=path
        while cursor['data'].get('parent') is not None:
            cd=cursor['data'];parent=e._existing(cd['parent']);ex=e._existing(cd['execution']);ed=ex['data']
            assert ex['family']=='primitives' and ed['before']==parent['data']['state'] and ed['after']==cd['state'] and ed['action']==cd['action']
            actions.append(ex['gid']);cursor=parent
        actions.reverse();assert actions==d['route_actions']
        assert ''.join(e._existing(q)['data']['action'] for q in actions)==path['data']['recipe']
        selected=[ring[0]];positions=[order[0]];assigned={order[0]:ring[0]}
        for q in actions:
            if e._existing(q)['data']['action']=='I':ring.rotate(-1);assigned[order[0]]=ring[0]
            else:order.rotate(-1);assigned.setdefault(order[0],ring[0])
            selected.append(ring[0]);positions.append(order[0])
        assert selected==d['route_roles'] and positions==d['route_slot_history']
        assert list(order)==d['route_slot_order'] and order[0]==d['route_slot'] and ring[0]==d['route_selected']
        config=[ring[0] if q==order[0] else d['route_anchor'] for q in slots] if d['route_mode']=='anchored-pair' else [assigned[q] for q in slots]
        assert config==d['route_config'] and ('shape_trials',new.canonical([d['route_capacity'],config])) in e.keys
        assert r['gid'] in returns and r['gid'] in e.address_source
    ok('All routes audited against actual I/S ancestry, role and slot changes, earned capacity, and Z0 return')
    for r in e.archives['workspace_executions']:
        d=r['data'];w=e._existing(d['workspace_record']);source=d['workspace_input'];slot=d['workspace_slots'][0]
        binding,ret,release=map(e._existing,d['workspace_actions'])
        assert [x['family'] for x in (binding,ret,release)]==['zero_bindings','zero_returns','zero_releases']
        assert binding['data']['source_record']==ret['data']['source_record']==source
        assert binding['gid']==ret['data']['binding_record']==release['data']['binding_record']
        assert binding['data']['slot_record']==ret['data']['slot_record']==release['data']['slot_record']==slot
        assert w['gid']<binding['gid']<ret['gid']<release['gid']<r['gid']
        assert e.shape_by_witness[r['gid']]==(d['workspace_role'],[source],[source])
        p=e._existing(d['workspace_pattern'])['data'];assert all(source!=e._existing(q)['data']['core_inputs'][0] for q in (p['core_first'],p['core_repeat']))
        mirror=e._existing(d['workspace_mirror'])['data'];assert mirror['workspace_before']==mirror['workspace_after']==[]
        assert [(t['workspace_before'],t['workspace_after']) for t in mirror['transitions']]==[([],[binding['gid']]),([binding['gid']],[binding['gid']]),([binding['gid']],[])]
        if d['workspace_route'] is not None:
            route=e._existing(d['workspace_route'])['data'];assert slot==route['route_slot'] and source==route['route_selected'] and d['workspace_role']==route['route_anchor']
    ok('Actual new binding/return/release effects and mirrors, not historical result retrieval')
p=pathlib.Path(old.__file__);h=hashlib.sha256(p.read_bytes()).hexdigest();a=build(old,True);b=build(new)
for e in (a,b):e.event('ordered',[128])
print('BASELINE128',json.dumps(metrics(a)),flush=True);print('UPGRADE128',json.dumps(metrics(b)),flush=True)
assert a.states==b.states and frontier(a)==frontier(b)
assert [r['data']['expanded_recipe'] for r in a.archives['cycles']]==[r['data']['expanded_recipe'] for r in b.archives['cycles']]
assert metrics(a)['distinct']==0 and metrics(b)['distinct']>0 and metrics(b)['distinct_both_lifecycle_roles']>0 and metrics(b)['mixed_routes']>0 and metrics(b)['walker_pending']>0
assert all(r['data']['command'] in (*COMMANDS,'ordered') for r in b.archives['events'])
ok('Matched 128 ticks; master state map and frontier unchanged, inherited walker active, no manual targets')
audit(b)
assert new.replay(b.records).records==structural(b)
ok('Full deterministic replay of stamped 128-tick archive')
c=build(new,True);c.event('ordered',[128]);c.event('ordered',[128]);print('UPGRADE256',json.dumps(metrics(c)),flush=True)
assert metrics(c)['open_slots_distinct']>0 and metrics(c)['live_witness_multi_reductions']>0 and len(c.paths)==176 and len(c.archives['cycles'])==13
audit(c)
for recipe in ('IS','SI','ISI'):
    r=next(r for r in c.archives['workspace_routes'] if c._existing(r['data']['route_path'])['data']['recipe']==recipe);d=r['data'];print('ROUTE',r['gid'],recipe,'roles',d['route_roles'],'slots',d['route_slot_history'],'config',d['route_config'],flush=True)
for r in c.archives['workspace_routes']:
    d=r['data']
    if d['route_mode']=='open-slots' and len(set(d['route_config']))>1:print('OPEN',r['gid'],c._existing(d['route_path'])['data']['recipe'],d['route_config'],flush=True);break
for r in c.archives['workspace_executions']:
    d=r['data']
    if d['workspace_role']!=d['workspace_input'] and d['workspace_input'] in c.live_lifecycle:print('CROSS',r['gid'],'role',d['workspace_role'],'source',d['workspace_input'],'effects',d['workspace_actions'],flush=True);break
ok('Longer autonomous run generated distinct multi-slot configurations and nested reductions backed by live witnesses')
s=build(new);s.event('ordered',[16]);f=frontier(s);paths=dict(s.paths);s.event('catchup',[2]);assert f==frontier(s) and paths==s.paths
ok('Manual catchup leaves master frontier and paths unchanged')
with tempfile.TemporaryDirectory() as td:
    path=str(pathlib.Path(td)/'archive.json');new.save(s,path);t=new.load(path);assert t.records==s.records
    g=s.archives['workspace_routes'][0]['gid']
    for k in ('characters','discoveries'):
        db=new.witness_db(path,k);row=db.execute('SELECT payload FROM witness WHERE gid=?',(g,)).fetchone();assert json.loads(row[0])==s._existing(g)
        owner=s.master_identity if k=='characters' else g
        assert db.execute('SELECT 1 FROM imprint WHERE owner=? AND event=?',(owner,g)).fetchone();db.close()
    s.event('ordered',[8]);t.event('ordered',[8]);assert structural(s)==structural(t)
ok('Bounded save/load, reciprocal route imprints and deterministic continuation')
assert hashlib.sha256(p.read_bytes()).hexdigest()==h;ok('Stage 27 unchanged')
print('LIMITS: User-authorised role/slot addressing, not a learned law. Pending route queue uses archive arrival order. Pair routes retain self configurations. Different paths may reuse a prior live witness. Open-slot branches are not yet arbitrary live heterogeneous function chains. Live dispatch remains association-return-release. Original walker, master scheduler and ray observer remain active. Fresh archive required; persistence bounded.',flush=True)
