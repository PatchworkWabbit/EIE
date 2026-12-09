#!/usr/bin/env python3
"""Regression tests for v0.4; only isolated temporary archives are written."""
import contextlib,copy,io,json,pathlib,subprocess,sys,tempfile
import eie_foundation_v0_4 as m
import eie_foundation_v0_3_1 as old

def capture(fn,*args):
    b=io.StringIO()
    with contextlib.redirect_stdout(b): fn(*args)
    return b.getvalue()
def ok(s): print('PASS '+s,flush=True)

a=old.Engine();a.event('run',[4,64,7]);prefix=copy.deepcopy(a.records)
b=m.replay(prefix)
assert len(b.records)==len(prefix)==3081
assert b.records==[{k:r[k] for k in ('gid','z0_tick','family','key','data')} for r in prefix]
ok('original 3081-record v0.3 history replays without changes')
with tempfile.TemporaryDirectory() as tmp:
    p=pathlib.Path(tmp)/'legacy.json';old.save(a,str(p));raw=p.read_bytes();head=pathlib.Path(str(p)+'.head.json').read_bytes()
    e=m.load(str(p));assert e.records==prefix
    before=copy.deepcopy(e.records)
    index=m.ArchiveIndex(e);direct,all_ids=index.direct('0')
    all_text=capture(m.navigation,e,'0','all');normal=capture(m.navigation,e,'0')
    # Independent raw-record extraction from output (not matching arbitrary #ids in JSON).
    decoder=json.JSONDecoder();remaining=all_text;printed={}
    for line in all_text.splitlines():
        if line.startswith('#') and (' [direct]' in line or ' [linked]' in line):
            marker=line+'\n';start=remaining.index(marker)+len(marker);record,end=decoder.raw_decode(remaining[start:]);printed[record['gid']]=record;remaining=remaining[start+end:]
    assert set(printed)==all_ids and all(printed[g]==before[g-1] for g in all_ids)
    zeros={r['gid'] for r in e.archives['paths'] if not any(r['data']['state'][1:])}
    prim={r['gid'] for r in e.archives['primitives'] if not any(r['data']['before'][1:]) or not any(r['data']['after'][1:])}
    assert len(zeros)==39 and len(prim)==97 and zeros|prim<=direct
    assert {r['gid'] for r in e.archives['compressions'] if r['data']['path'] in zeros}<=all_ids
    assert {r['gid'] for r in e.archives['path_index'] if r['data']['path'] in zeros}<=all_ids
    assert set(r['gid'] for r in e.archives['slots'])<=all_ids
    assert 'PRIMITIVES (' not in normal and '39 recorded S/I paths' in normal and 'END ALL' in all_text
    assert '0 all' in normal
    ok(f'0 all printed {len(printed)} complete raw records; {len(zeros)} zero paths and {len(prim)} directly matching primitive executions; no truncation')
    ori=m.ArchiveIndex(e).direct('i0')[0]; assert all(r['gid'] not in ori for r in e.archives['paths'] if r['data']['state'][0]!='i0' or any(r['data']['state'][1:]))
    assert all(r['gid'] in ori for r in e.archives['paths'] if r['data']['state']==['i0','','','',''])
    assert not m.ArchiveIndex(e).direct('999999')[1]
    assert m.ArchiveIndex(e).trace(63)[-1]==63
    # All read-only commands except debug check (which invokes isolated replay).
    original=(m.S,m.I,m.Engine.event,m.save)
    def forbidden(*args,**kwargs): raise AssertionError('read-only lookup executed discovery')
    m.S=m.I=m.Engine.event=m.save=forbidden
    try:
        for q in ('0','4','-2','i','2+3i','-i0'):
            capture(m.navigation,e,q);capture(m.navigation,e,q,'all')
        for cmd in ([],['number','0'],['stats'],['family','slots'],['record','63'],['trace','63'],['links','63'],['frontier'],['visits'],['feedback']): capture(m.debug_lookup,e,cmd)
    finally: m.S,m.I,m.Engine.event,m.save=original
    assert e.records==before and p.read_bytes()==raw and pathlib.Path(str(p)+'.head.json').read_bytes()==head
    assert 'PASS' in capture(m.debug_lookup,e,['check'])
    ok('number lookup, exact oriented zero, debug commands and provenance are read-only; isolated check passes')
    # Copy verified old archive and progress independently, as migration does.
    newp=pathlib.Path(tmp)/'new.json';m.save(e,str(newp));e.event('explore',[5,16]);m.save(e,str(newp));r=m.load(str(newp));assert r.records==e.records and r.records[:len(prefix)]==prefix
    assert p.read_bytes()==raw and pathlib.Path(str(p)+'.head.json').read_bytes()==head
    assert len(r.archives['visits'])==16 and len(r.paths)>len(a.paths)
    # New placement visits each have <=1 actual path primitive between visits.
    count=0
    for rec in r.records[len(prefix):]:
        if rec['family']=='primitives': count+=1
        if rec['family']=='visits': assert count<=1;count=0
    assert count==0
    ok(f'old archive untouched; new archive {len(r.records)} records, {len(r.paths)} paths, 16 visits; at most one primitive per visit; replay passed')
    # CLI on an isolated copy, invalid arguments do not crash.
    out=subprocess.run([sys.executable,m.__file__,'--archive',str(newp)],input='0\n0 all\ndebug\ndebug number 0\ndebug record 1\ndebug links 1\ndebug frontier\ndebug check\nhelp\nquit\n',capture_output=True,text=True,check=True)
    assert 'END ALL' in out.stdout and 'DEBUG (read only)' in out.stdout and 'Direct IDs:' in out.stdout and 'PASS: deterministic replay' in out.stdout and not out.stderr
    ok('CLI full lookup, debug and help commands')
# Fresh scheduler and unresolved slot feedback.
e=m.Engine();e.event('slot',['S','II',0]);request=e.archives['wanted'][0];blocked=e.archives['slots'][0];assert blocked['data']['status']=='unresolved_within_bound'
e.event('explore',[4,64]);found=[r for r in e.archives['wanted'] if r['data']['status']=='found' and r['data']['request']==request['gid']];assert len(found)==1
w=e.records[found[0]['data']['evidence']-1];assert w['family']=='feedback' and w['data']['kind']=='slot_closure';d=w['data'];assert e.states['S'+d['gap_recipe']]==tuple(request['data']['target']);assert blocked==e.records[blocked['gid']-1] and blocked['data']['status']=='unresolved_within_bound'
m.replay(e.records)
ok(f'previously unresolved slot closed by existing path evidence #{w["gid"]}; original blocked record retained; replay passed')
# Explicit original batch behavior continues to populate all legacy families.
e.event('run',[4,64,7]);assert all(e.archives[k] for k in ('groups','divisions','deadlocks','approaches','tangents','slots'));m.replay(e.records)
ok('legacy batch command retains all original discovery families and replays after new placement events')
print('DONE: all regression assertions passed')
