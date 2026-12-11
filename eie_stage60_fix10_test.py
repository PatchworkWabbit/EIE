"""Fix 10 repeated ordinary exploration, staged activation, no manual operands."""
import argparse, importlib.util, json, time, resource, tempfile, subprocess, sys, shutil, hashlib, gc
from pathlib import Path
BASE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('engine',BASE/'eie_foundation_v0_6_stage60_repeated_exploration.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
commands='zero-enable zn-enable role-enable expression-enable shape-enable return-coverage knowledge-connect knowledge-reuse resource-availability slot-availability character-links immediate-sheet-expansion closed-expression-enable structural-execution-enable closed-result-reuse-enable archive-capacity-enable recipe-roles-enable coordinate-first-enable universal-learning-enable reciprocal-learning-enable birth-inheritance-enable constructor-enable directional-spring-enable shared-location-enable typed-execution-enable core-definitions-enable operational-reuse-enable recursive-splitter-enable'.split()
def init():
    e=m.Engine()
    for c in commands:e.event(c,[])
    e.event('ordered',[8])
    for c in ('recursive-merger-enable','local-pre-return-enable','master-update-enable'):e.event(c,[])
    e.event('ordered',[8])
    for c in ('zn-inheritance-enable','execution-recovery-enable'):e.event(c,[])
    return e
families='paths primitives plane counter cycles roles learning_lineages universal_learning constructor_transitions shared_locations operational_primitive_uses recursive_splitter_uses recursive_merger_uses local_pre_return_uses zn_inheritance_uses execution_recovery_uses nested_candidates products relations'.split()
def snap(e):
    out={f:len(e.archives[f]) for f in families}
    out.update(records=len(e.records),master_returns=len(e.master_update_returns),core=len(e.core_definition_roles),connected_roles=len(e.operational_roles),pending_split=len(e.recursive_splitter_pending),pending_merge=len(e.recursive_merger_pending),pending_recovery=sum(map(len,e.execution_pending.values())),fresh_spring=sum(r['data']['kind']=='new local primitive transition' for r in e.archives['constructor_transitions']),reused_spring=sum(r['data']['kind']=='witnessed transition reused locally' for r in e.archives['constructor_transitions']),master_units=e.ordered_units,master_spine=e.ordered_spine,master_turn=e.ordered_turn,master_stage=e.ordered_stage)
    return out
def verify(e):
    assert len(e.core_definition_roles)==5 and e.operational_roles==set(e.roles.values())
    assert {e.roles[k] for k in m._CORE_DEFINITION_NAMES}==set(e.core_definition_roles)
    for r in e.archives['paths']:
        d=r['data'];st=m.ROOT
        for a in d['recipe']:
            assert a in ('I','S');st=m.I(st) if a=='I' else m.S(st)[0]
        assert list(st)==d['state'],r['gid']
    for r in e.archives['constructor_transitions']:
        d=r['data'];info=e._shared_transition(d['spring_path']);assert info is not None and info[1]==d['spring_anchor'] and info[2]==d['spring_execution'],r['gid']
    for ret,rs in e.master_update_returns.items():
        d=e._existing(ret)['data'];b=d['binding_record'];owner=d['slot_record'];release=e.keys['zero_releases',str(b)]
        assert b<ret<release and d['master_update_owner']==owner and all(q<ret for q in rs)
        assert all(ret in e.sheet_master_returns[q] for q in rs)
        for g in d['master_update_steps']:
            t=e._existing(g)['data'];assert b<g<ret and t['spring_binding']==b and t['spring_owner']==owner and t['spring_path'] in d['master_update_paths']
    for r in e.archives['recursive_merger_uses']:
        d=r['data'];assert ''.join(e._existing(q)['data']['recipe'] for q in d['merge_paths'])==e._existing(d['merge_path'])['data']['recipe']
    for r in e.archives['zn_inheritance_uses']:
        d=r['data'];assert d['inherit_origin']<d['inherit_return']<d['inherit_owner']<d['inherit_binding']<r['gid'];assert d['inherit_path'] in e._existing(d['inherit_return'])['data']['master_update_paths']
        assert r['gid']<e.keys['zero_returns',str(d['inherit_binding'])]
    for r in e.archives['execution_recovery_uses']:
        d=r['data'];old=e._existing(d['repair_request'])['data'];assert old['constructor_path'] is None and old['constructor_execution'] is None and old['constructor_owner']==d['repair_owner']
        assert d['repair_request']<d['repair_binding']<r['gid']<e.keys['zero_returns',str(d['repair_binding'])]
def fingerprint(records):
    h=hashlib.sha256()
    for r in records:h.update(m.canonical(m.structural_record(r)).encode());h.update(b'\n')
    return h.hexdigest()
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--slices',nargs='+',type=int,default=[8,8,4,4]);p.add_argument('--json-persistence',action='store_true');a=p.parse_args()
    e=init();print('BASE',json.dumps(snap(e)),flush=True);print('CORE',e.core_definition_roles,flush=True)
    prior=fingerprint(e.records);work=0
    for n in a.slices:
        count=len(e.records);head=e.records[-1]['hash'];start=time.monotonic();e.event('ordered',[n]);work+=n
        assert e.records[count-1]['hash']==head and fingerprint(e.records[:count])==prior
        verify(e);prior=fingerprint(e.records)
        print('SLICE',work,'seconds',round(time.monotonic()-start,3),'peak_rss_kib',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,json.dumps(snap(e)),flush=True)
    print('PASS ordinary repeated work, immutable structural prefixes, path reconstruction, spring and return evidence',flush=True)
    f=m.replay(e.records);assert fingerprint(f.records)==prior and snap(f)==snap(e);verify(f);del f;gc.collect();print('PASS deterministic replay and derived metrics',flush=True)
    if a.json_persistence:
        with tempfile.TemporaryDirectory() as td:
            path=str(Path(td)/'archive.json');m.stage3_save(e,path);f=m.load(path);assert f.records==e.records and snap(f)==snap(e);verify(f);del f;gc.collect()
            print('PASS JSON/checkpoint reload',flush=True)
    with tempfile.TemporaryDirectory() as td:
        p=Path(td)/'renamed.py';shutil.copyfile(m.__file__,p);assert m.BUILD_VERSION in subprocess.check_output([sys.executable,str(p),'--version'],text=True)
    print('PASS renamed build identity',flush=True)
