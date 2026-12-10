import hashlib,tempfile
from pathlib import Path
import eie_foundation_v0_6_stage41_fix4_nested as old
import eie_foundation_v0_6_stage42_fix4_capacity as new
from eie_foundation_v0_6_stage40_fix4_execution_test import init,structure

def start(m,structural=False):
    e=init(m.Engine,structural)
    for cmd in ('structural-execution-enable','closed-result-reuse-enable'):e.event(cmd,[])
    return e

def check(e):
    caps=[r for r in e.archives['shape_splits'] if 'capacity_resources' in r['data']]
    for r in caps:
        d=r['data'];tokens=d['capacity_resources'];slots=d['shape_slots']
        assert len(tokens)==len(slots)==len(set(tokens))==len(set(slots))
        for q,t in zip(slots,tokens):
            assert t<q<r['gid'] and t in e.sheet_master_returns
            assert e._existing(q)['data']['capacity_resource']==t
            assert (q,t) in e.walk_edges
        assert r['gid'] in e.sheet_master_returns
    mixed=[]
    for r in e.archives['work_allowances']:
        d=r['data']
        if 'master_resource_ceiling' not in d:continue
        ps=d['allowance_action_paths'];es=d['allowance_action_executions']
        assert len(ps)==len(es)==len(set(es))<=d['master_resource_ceiling']
        for p,x in zip(ps,es):assert e._existing(p)['data']['execution']==x
        assert d['earned_actions']==d['completed_tokens']==''.join(e._existing(x)['data']['action'] for x in es)
        if set(d['earned_actions'])=={'I','S'}:mixed.append(d['earned_actions'])
    return caps,mixed

def stats(e):
    return dict(records=len(e.records),resources=len(e.sheet_master_returns),paths=len(e.paths),cycles=len(e.archives['cycles']),widest_split=max(len(r['data']['shape_slots']) for r in e.archives['shape_splits']),work_passes=sum(len(r['data']['completed_tokens']) for r in e.archives['work_allowances']))

def main():
    before=hashlib.sha256(Path(old.__file__).read_bytes()).hexdigest()
    a=start(old,True);b=start(new,True);b.event('archive-capacity-enable',[])
    for _ in range(7):
        a.event('ordered',[4]);b.event('ordered',[4])
    assert a.states==b.states
    assert (a.ordered_units,a.ordered_spine,a.ordered_turn,a.ordered_stage)==(b.ordered_units,b.ordered_spine,b.ordered_turn,b.ordered_stage)
    caps,mixed=check(b);assert caps and mixed and max(len(r['data']['shape_slots']) for r in caps)>5
    print('PASS matched 28 autonomous ticks; original primitive map and master frontier identical',flush=True)
    print('Stage 41:',stats(a),flush=True);print('Stage 42:',stats(b),flush=True)
    print('PASS mixed I/S allowances:',mixed,flush=True)
    print('PASS archive-backed capacity widths:',[len(r['data']['shape_slots']) for r in caps],flush=True)
    with tempfile.TemporaryDirectory() as td:
        path=str(Path(td)/'archive.json');a=start(old);a.event('ordered',[20]);old.save(a,path)
        b=new.load(path);prefix=list(b.records);assert prefix==a.records
        b.event('archive-capacity-enable',[]);b.event('ordered',[4]);assert b.records[:len(prefix)]==prefix
        caps,mixed=check(b);assert caps and mixed
        new.save(b,path);c=new.load(path);assert b.records==c.records and b.walk_edges==c.walk_edges and b.sheet_master_returns==c.sheet_master_returns
        print('PASS same-file migration and physical replay:',len(prefix),'historical records;',len(c.records),'total stamped records',flush=True)
        b.event('ordered',[1]);c.event('ordered',[1]);assert structure(b)==structure(c)
        print('PASS deterministic continuation',flush=True)
    assert hashlib.sha256(Path(old.__file__).read_bytes()).hexdigest()==before
    print('PASS Stage 41 unchanged:',before,flush=True)
    print('LIMIT: actual master-imprinted resources, not command/coverage bookkeeping, back new capacity. Automatic work still follows existing orientation calls and queue. General callable composition, general equivalence, scheduler learning and independent arithmetic recognition remain outstanding.',flush=True)
if __name__=='__main__':main()
