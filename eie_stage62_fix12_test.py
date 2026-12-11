"""Isolated archive tests, no user archive access."""
import importlib.util, json, tempfile, os, subprocess, sys, sqlite3, shutil
from pathlib import Path
BASE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('engine',BASE/'eie_foundation_v0_6_stage62_archive_recovery.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
commands='zero-enable zn-enable role-enable expression-enable shape-enable return-coverage knowledge-connect knowledge-reuse resource-availability slot-availability character-links immediate-sheet-expansion closed-expression-enable structural-execution-enable closed-result-reuse-enable archive-capacity-enable recipe-roles-enable coordinate-first-enable universal-learning-enable reciprocal-learning-enable birth-inheritance-enable constructor-enable directional-spring-enable shared-location-enable typed-execution-enable core-definitions-enable operational-reuse-enable recursive-splitter-enable recursive-merger-enable local-pre-return-enable master-update-enable zn-inheritance-enable execution-recovery-enable'.split()
def check(condition,label):
    assert condition,label
    print('PASS',label,flush=True)
def fail(fn,label):
    try:fn()
    except (ValueError,sqlite3.Error):print('PASS',label,flush=True)
    else:raise AssertionError(label)
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='crash':
        path=sys.argv[2];e=m.load(path);e.event('ordered',[1]);m._stage61_witness_sync=lambda *a:os._exit(73);m.save(e,path);raise AssertionError('crash not injected')
    e=m.Engine()
    for c in commands:e.event(c,[])
    e.event('ordered',[4]);print('initial records',len(e.records),flush=True)
    with tempfile.TemporaryDirectory() as td:
        p=str(Path(td)/'archive.json');m.save(e,p)
        before=m.archive_integrity(p,True);print('initial integrity',json.dumps(before),flush=True)
        check(all(x['state']=='current' for x in before['sidecars'].values()),'JSON and both SQLite sidecars with deep integrity')
        check(m.load(p).records==e.records,'exact reload')
        lock=m._archive_lock(p)
        try:fail(lambda:m.save(e,p),'concurrent save excluded');fail(lambda:m.witness_sync(e,p),'concurrent startup sync excluded')
        finally:os.unlink(lock)
        proc=subprocess.run([sys.executable,__file__,'crash',p]);check(proc.returncode==73,'separate process interrupted after JSON commit before SQLite sync')
        after=m.archive_integrity(p,True);print('interrupted integrity',json.dumps(after),flush=True)
        check(after['lock_present'] and after['count']>before['count'] and all(x['state']=='lagging' for x in after['sidecars'].values()),'stale lock retained and sidecar lag diagnosed')
        e2=m.load(p);fail(lambda:m.save(e2,p),'interrupted lock not automatically removed')
        os.rename(p+'.lock',p+'.lock.old');m.save(e2,p)
        recovered=m.archive_integrity(p,True);print('recovered integrity',json.dumps(recovered),flush=True)
        check(all(x['state']=='current' for x in recovered['sidecars'].values()) and m.load(p).records==e2.records,'resync exact committed history after verified stopped writer')
        m.write_atomic(p+'.head.json',m.checkpoint(e.records));check(m.load(p).records==e2.records,'older checkpoint accepted as valid prefix');m.save(e2,p)
        damaged=str(Path(td)/'damaged.json')
        for suffix in ('','.head.json','.characters.sqlite','.discoveries.sqlite'):shutil.copyfile(p+suffix,damaged+suffix)
        with open(damaged) as f:obj=json.load(f)
        gid=next(r['gid'] for r in e2.archives['paths'] if r['data']['recipe']);obj['records'].pop(gid-1);m.write_atomic(damaged,obj)
        fail(lambda:m.load(damaged),'missing raw record rejected by normal load')
        q=m.repair_work(damaged,8);check(q['exact_archive_verified'],'missing path restored from surviving witnesses and independently replayed')
        dest=str(Path(td)/'restored.json');rest=m.repair_export(damaged,dest)
        check(m.load(dest).records==e2.records and rest[0]['gid']==gid,'separate recovery export exact identity and original clocks')
        db=sqlite3.connect(p+'.characters.sqlite')
        with db:db.execute("UPDATE witness SET payload='{}' WHERE gid=1")
        db.close();head=m.load(p).records[-1]['hash'];e2.event('ordered',[1]);fail(lambda:m.save(e2,p),'conflicting sidecar blocks save before JSON changes');check(m.load(p).records[-1]['hash']==head,'conflict preserved committed head')
        print('final tested committed records',recovered['count'],flush=True)
        rename=Path(td)/'renamed.py';shutil.copyfile(m.__file__,rename);check(m.BUILD_VERSION in subprocess.check_output([sys.executable,str(rename),'--version'],text=True),'renamed build identity')
    # Compare fresh all-enabled ordinary discovery against the exact parent build.
    parent_spec=importlib.util.spec_from_file_location('parent',BASE/'eie_foundation_v0_6_stage61_emergence_audit.py')
    parent=importlib.util.module_from_spec(parent_spec);parent_spec.loader.exec_module(parent)
    a=parent.Engine();b=m.Engine()
    for c in commands:a.event(c,[]);b.event(c,[])
    for n in (4,1):a.event('ordered',[n]);b.event('ordered',[n])
    check([parent.structural_record(r) for r in a.records]==[m.structural_record(r) for r in b.records],'Stage 61/62 identical structural discovery stream through five work units')
    check(len(b.core_definition_roles)==5,'all five foundational connections retained')
