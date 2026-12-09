"""Bounded regression: original routes retained and returned associations indexed."""
import json
import eie_foundation_v0_6_stage28_fix9_routes as old
import eie_foundation_v0_6_stage29_restored as new

def build(m, replay=True):
    e=m.Engine(replay=replay)
    for cmd in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable'):e.event(cmd,[])
    e.event('ordered',[64])
    return e

a=build(old);b=build(new,False)
assert a.states==b.states
assert (a.ordered_units,a.ordered_turn,a.ordered_spine,a.ordered_stage,a.ordered_lane)==(b.ordered_units,b.ordered_turn,b.ordered_spine,b.ordered_stage,b.ordered_lane)
assert [r['data']['expanded_recipe'] for r in a.archives['cycles']]==[r['data']['expanded_recipe'] for r in b.archives['cycles']]
print('PASS identical original master frontier and primitive state map',flush=True)
for e in (a,b):
    routes=e.archives['workspace_routes'];live=e.archives['workspace_executions']
    print(e.__class__.__module__,json.dumps(dict(paths=len(e.paths),cycles=len(e.archives['cycles']),records=len(e.records),routes=len(routes),mixed_routes=sum('I' in e._existing(r['data']['route_path'])['data']['recipe'] and 'S' in e._existing(r['data']['route_path'])['data']['recipe'] for r in routes),live=len(live),distinct=sum(r['data']['workspace_role']!=r['data']['workspace_input'] for r in live),returned=len(e.archives['zero_returns']))),flush=True)
assert b.archives['workspace_routes']
assert all(r['data']['source_record'] in b.address_source for r in b.archives['zero_returns'])
assert all((0,r['data']['source_record']) in b.walk_edges for r in b.archives['zero_returns'] if r['data']['source_record']!=0)
print('PASS all returned associations indexed and linked to Z0',flush=True)
assert new.replay(b.records).records==[new.structural_record(r) for r in b.records]
print('PASS deterministic replay',flush=True)
