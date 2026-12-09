"""Diagnostic only. Does not change Stage 23 or write its archive."""
import hashlib, json, collections, pathlib
import eie_foundation_v0_6_stage23_fix8 as m

class WithoutRayObserver(m.Engine):
    def _observe_rays(self):
        pass

def build(cls):
    e=cls(replay=True) # structural diagnostics; no timestamp/persistence claim
    for cmd in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable'):
        e.event(cmd,[])
    return e

def metrics(e):
    return dict(paths=len(e.paths),cycles=len(e.archives['cycles']), roles=sorted(e.roles),
        relations=dict(collections.Counter(r['data']['kind'] for r in e.archives['relations'])),
        applications=dict(collections.Counter(e._existing(r['data']['applied_role'])['data']['name'] for r in e.archives['role_applications'])),
        **{f:len(e.archives[f]) for f in ('shape_splits','nested_reuses','recursive_expressions','pattern_candidates','pattern_confirmations','provisional_expressions','provisional_resolutions','route_comparisons','route_reuses','expression_cycles')},records=len(e.records))

if __name__=='__main__':
    p=pathlib.Path(m.__file__); before=hashlib.sha256(p.read_bytes()).hexdigest()
    a=build(m.Engine); b=build(WithoutRayObserver); c=build(m.Engine)
    for label,e in [('baseline',a),('observer_off_from_genesis',b),('observer_off_after_64',c)]:
        try:
            e.event('ordered',[64]); print(label,'64',json.dumps(metrics(e)),flush=True)
            if label=='observer_off_after_64':e._observe_rays=lambda:None
            e.event('ordered',[64]); print(label,'128',json.dumps(metrics(e)),flush=True)
        except Exception as ex:
            print(label,'ERROR',repr(ex),flush=True);raise
    print('Master cycle recipes equal:', all([r['data']['expanded_recipe'] for r in e.archives['cycles']]==[r['data']['expanded_recipe'] for r in a.archives['cycles']] for e in (b,c)),flush=True)
    print('Source unchanged:', before==hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
