#!/usr/bin/env python3
import ast, hashlib, json, pathlib, tempfile
from collections import Counter
import eie_foundation_v0_6_stage28_fix9_routes as old
import eie_foundation_v0_6_stage29_restored as removed
import eie_foundation_v0_6_stage30_restoration as new

def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
originals={m.__file__:sha(m.__file__) for m in (old,removed)}
def funcs(m):
    return Counter((n.name,ast.dump(n,include_attributes=False)) for n in ast.walk(ast.parse(pathlib.Path(m.__file__).read_text())) if isinstance(n,ast.FunctionDef))
a,b=funcs(old),funcs(new)
assert Counter(x[0] for x in (a-b).elements())=={'witness_sync':1}
assert Counter(x[0] for x in (b-a).elements())=={'witness_sync':1,'_return_zero':1}
print('PASS all Stage 28 function bodies retained except witness_sync imprint extension; one return override added',flush=True)
def build(m,physical=False):
    e=m.Engine(replay=not physical)
    for cmd in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable'):e.event(cmd,[])
    return e
def frontier(e):return (e.ordered_units,e.ordered_turn,e.ordered_spine,e.ordered_stage,e.ordered_lane)
def metrics(e):return {**{f:len(e.archives[f]) for f in ('cycles','roles','relations','zero_returns','workspace_routes','workspace_executions')},'paths':len(e.paths),'records':len(e.records),'relation_types':dict(Counter(r['data'].get('kind') for r in e.archives['relations']))}
base=build(old);e=build(new,True)
for obj in (base,e):obj.event('ordered',[64])
assert base.states==e.states and frontier(base)==frontier(e)
print('BASELINE64',json.dumps(metrics(base)),flush=True);print('RESTORED64',json.dumps(metrics(e)),flush=True)
print('PASS original master frontier and state map',flush=True)
for role in ('add','negative','difference','group','multiply'):assert role in e.roles,role
assert hasattr(e,'_observe_rays')
print('PASS restored observer and active recognition roles; not proof of independent emergence',flush=True)
def verify_returns(e):
    for r in e.archives['zero_returns']:
        source=r['data']['source_record'];assert source in e.address_source
        for anchor in (0,e.master_identity):
            if source!=anchor:assert (anchor,source) in e.walk_edges and (source,anchor) in e.walk_edges
    print('PASS',len(e.archives['zero_returns']),'returns indexed and linked reciprocally to blank marker and actual master',e.master_identity,flush=True)
verify_returns(e)
assert new.replay(e.records).records==[new.structural_record(r) for r in e.records]
print('PASS deterministic 64-tick replay',flush=True)
s=build(new,True);s.event('ordered',[16]);verify_returns(s)
with tempfile.TemporaryDirectory() as td:
    path=str(pathlib.Path(td)/'archive.json');new.save(s,path);t=new.load(path);assert t.records==s.records
    root=s.master_identity
    ch=new.witness_db(path,'characters');di=new.witness_db(path,'discoveries')
    try:
        master_events={g for (g,) in ch.execute('SELECT DISTINCT event FROM imprint WHERE owner=?',(root,))}
        assert set(range(root,len(s.records)+1))<=master_events
        for r in s.archives['zero_returns']:
            g=r['gid'];slot=r['data']['slot_record'];src=r['data']['source_record']
            for owner in (slot,root):
                row=ch.execute('SELECT snapshot FROM imprint WHERE owner=? AND event=? AND peer=?',(owner,g,g)).fetchone();assert row and json.loads(row[0])==new.stamped_id(r)
            for peer in (root,slot,src):
                row=di.execute('SELECT snapshot FROM imprint WHERE owner=? AND event=? AND peer=?',(g,g,peer)).fetchone();assert row and json.loads(row[0])==new.stamped_id(s._existing(peer))
        for db in (ch,di):
            for g,payload in db.execute('SELECT gid,payload FROM witness'):assert json.loads(payload)==s._existing(g)
            assert db.execute('SELECT COUNT(*) FROM witness').fetchone()[0]==len(s.records)
        print('PASS physical master imprints',len(master_events),'events; all',len(s.archives['zero_returns']),'participating ZN return imprints and reciprocal stamps; both full witness stores',flush=True)
    finally:ch.close();di.close()
    sheet=new.historical_sheet(s,path,root,True)
    assert {r['interaction_id'] for r in sheet['historical_imprints']}>=master_events
    print('PASS actual master character sheet exposes all saved master imprints',flush=True)
    s.event('ordered',[4]);t.event('ordered',[4]);assert [new.structural_record(r) for r in s.records]==[new.structural_record(r) for r in t.records]
    new.save(s,path);assert new.load(path).records==s.records
    ch=new.witness_db(path,'characters')
    try:assert ch.execute('SELECT COUNT(DISTINCT event) FROM imprint WHERE owner=?',(root,)).fetchone()[0]==len(s.records)-root+1
    finally:ch.close()
    print('PASS exact save/load and continuation, subsequent save extends master history',flush=True)
assert all(sha(p)==h for p,h in originals.items());print('PASS Stage 28 and Stage 29 unchanged',flush=True)
print('LIMITS: Restoration preserves inherited supplied observers and addressing. No independent replacement claimed. Physical persistence bounded; new build requires separate archive. No historical runtime archive migration tested.',flush=True)
