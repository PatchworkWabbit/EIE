"""Fix 13: read-only readiness diagnostics on ordinary exploration. No user archive."""
import importlib.util, json, hashlib, sys, subprocess, tempfile, shutil, argparse, gc
from pathlib import Path
BASE=Path(__file__).resolve().parent
def load_module(name,path):
    spec=importlib.util.spec_from_file_location(name,BASE/path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
m=load_module('stage63','eie_foundation_v0_6_stage63_coordinate_readiness.py')
p=load_module('stage62','eie_foundation_v0_6_stage62_archive_recovery.py')
commands='zero-enable zn-enable role-enable expression-enable shape-enable return-coverage knowledge-connect knowledge-reuse resource-availability slot-availability character-links immediate-sheet-expansion closed-expression-enable structural-execution-enable closed-result-reuse-enable archive-capacity-enable recipe-roles-enable coordinate-first-enable universal-learning-enable reciprocal-learning-enable birth-inheritance-enable constructor-enable directional-spring-enable shared-location-enable typed-execution-enable core-definitions-enable operational-reuse-enable recursive-splitter-enable recursive-merger-enable local-pre-return-enable master-update-enable zn-inheritance-enable execution-recovery-enable'.split()
def init(mod):
    e=mod.Engine()
    for c in commands:e.event(c,[])
    return e
def fingerprint(e):
    h=hashlib.sha256()
    for r in e.records:h.update(m.canonical(m.structural_record(r)).encode());h.update(b'\n')
    return h.hexdigest()
def state(e):
    return (len(e.records),e.records[-1]['hash'],tuple(e.coordinate_pending),tuple(sorted(e.coordinate_ready)),tuple(e.live_waiting),tuple(e.nested_queue),tuple(e.shape_trials_queue),tuple((k,tuple(v)) for k,v in e.learning_offers.items()))
def check(x,label):
    assert x,label
    print('PASS',label,flush=True)
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--long',action='store_true');a=parser.parse_args()
    e=init(m);b=init(p)
    for n in (4,4):e.event('ordered',[n]);b.event('ordered',[n])
    check(fingerprint(e)==fingerprint(b),'Stage 62/63 structural equality, 8 ordinary units')
    check(len(e.core_definition_roles)==5 and e.operational_roles==set(e.roles.values()),'five core connections and all earned role connectivity')
    initial=state(e);d=m.coordinate_readiness(e,True);check(initial==state(e),'audit does not change archive or queues')
    f=m.replay(e.records);check(fingerprint(f)==fingerprint(e),'deterministic replay at 8 units');del f,b;gc.collect()
    with tempfile.TemporaryDirectory() as td:
        renamed=Path(td)/'renamed.py';shutil.copyfile(m.__file__,renamed)
        check(m.BUILD_VERSION in subprocess.check_output([sys.executable,str(renamed),'--version'],text=True),'renamed version identity')
    if a.long:
        # Same slice boundaries as parent trace except the first eight split into two.
        # Event IDs differ; numerical progression and readiness are compared, not hashes.
        work=8
        for n in (8,8,8,4,4,4,4):
            e.event('ordered',[n]);work+=n
            st=state(e);d=m.coordinate_readiness(e,True);assert st==state(e)
            print('SLICE',work,json.dumps(d),flush=True)
        check(bool(e.coordinate_ready),'first earned coordinate context reaches readiness naturally')
        for g in e.coordinate_ready:
            for c in e.coordinate_contexts[g]:
                assert c['done'] and len(c['visits'])==6
                for v in c['visits']:
                    x=e._existing(v)['data'];p0=e._existing(x['coordinate_anchor'])['data'];p1=e._existing(x['coordinate_path'])['data'];ex=e._existing(x['coordinate_execution'])['data']
                    assert ex['before']==p0['state'] and ex['after']==p1['state'] and p1['parent']==x['coordinate_anchor']
        check(True,'all completed contexts have six independently witnessed transitions per slot')
        check(len(e.core_definition_roles)==5 and e.operational_roles==set(e.roles.values()),'five core definitions and earned role connections after long run')
        print('FINAL',json.dumps({'records':len(e.records),'paths':len(e.paths),'ready':len(e.coordinate_ready),'uses':d['natural_route_uses'],'typed_eligible':d['typed_eligible_requests'],'live_queue_reasons':d['live_queue_reasons']}),flush=True)
