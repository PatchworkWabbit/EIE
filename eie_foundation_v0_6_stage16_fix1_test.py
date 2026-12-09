#!/usr/bin/env python3
"""Fix 1 regression: witnessed traversal, not a new mathematical interpreter.
Requires the preserved Stage 15 source alongside this standalone new engine.
"""
import collections, hashlib, json, pathlib, tempfile, time
import eie_foundation_v0_6_stage15 as old
import eie_foundation_v0_6_stage16_fix1 as new

def build(m):
    e=m.Engine()
    for c in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable'):
        e.event(c,[])
    return e

def frontier(e):
    return e.ordered_units,e.ordered_turn,e.ordered_spine,e.ordered_stage,e.ordered_lane

def snapshot(e):
    return [new.structural_record(r) for r in e.records]

def metrics(e):
    rows=e.archives['shape_trials']
    roles=collections.Counter(e._existing(g)['data']['name'] for r in rows
        for g in r['data'].get('shape_sources',[]) if g and e._existing(g)['family']=='roles')
    return {'records':len(e.records),'paths':len(e.paths),'master_cycles':len(e.archives['cycles']),
            'trials':len(rows),'role_trials':sum(any(g and e._existing(g)['family']=='roles' for g in r['data'].get('shape_sources',[])) for r in rows),
            'role_occurrences':dict(roles),'provisional_candidates':len(e.archives['pattern_candidates'])}

def validate_walks(e):
    n=0
    for r in e.archives['shape_trials']:
        d=r['data']; shape=e._existing(d['shape_record'])['data']
        if 'walk_seed' in d:
            assert d['walk_seed']==d['shape_record'] and d['shape_sources']==shape['shape_components']
            continue
        if 'walk_witness' not in d:continue
        n+=1; p=e._existing(d['parent_trial'])['data'];w=e._existing(d['walk_witness']);
        i=shape['shape_slots'].index(d['advanced_slot']);before=p['shape_sources'];after=d['shape_sources']
        assert before[i]==d['walk_from'] and after[i]==d['walk_to'] and before[i]!=after[i]
        assert before[:i]==after[:i] and before[i+1:]==after[i+1:]
        a,b=d['walk_from'],d['walk_to'];assert w['gid']<r['gid']
        if a is None or b is None:
            assert w['family']=='zero_releases'
            assert e._existing(w['data']['binding_record'])['data']['source_record']==(b if a is None else a)
        else:
            refs=new.references(w)|{w['gid']}
            refs.update(g for g in e.roles.values() if e._existing(g)['data'].get('evidence')==w['gid'])
            info=e.shape_by_witness.get(w['gid'])
            if info:
                role,inputs,outputs=info;refs.update([role,*inputs,*outputs])
            assert {a,b}<=refs,(a,b,w['gid'],refs)
        assert e.walk_edges[a or 0,b or 0]==w['gid']
    return n

def ok(s):print('PASS',s,flush=True)

p=pathlib.Path(old.__file__);h=hashlib.sha256(p.read_bytes()).hexdigest()
a,b=build(old),build(new)
for ticks in (256,512,768,1024):
    a.event('ordered',[256]);b.event('ordered',[256])
    assert frontier(a)==frontier(b)
    assert a.states==b.states
    print('AUTONOMOUS',ticks,'STAGE15',json.dumps(metrics(a)),'FIX1',json.dumps(metrics(b)),flush=True)
assert not a.address_source.keys()-set([0])-set(a.shape_source_seen)
assert b.address_successor=={} and b.shape_waiting=={}
assert set(b.address_source)==(b.shape_source_seen-{None})|{0}
assert metrics(b)['role_trials']>metrics(a)['role_trials']
assert validate_walks(b)>0
ok('Autonomous association trials follow actual prior witnesses; each changes only its recorded slot; no archive-adjacency successor edges')
ok('Original master frontier and complete primitive state map match Stage 15 at every checkpoint')
print('WALK_COUNTS',json.dumps({'validated_advances':validate_walks(b),'seeds':sum('walk_seed' in r['data'] for r in b.archives['shape_trials']),'edges':len(b.walk_edges),'pending_tasks':sum(map(len,b.walk_expanders.values())),'parked_tasks':sum(map(len,b.walk_parked.values()))}),flush=True)
# Check graph connectivity for admitted associations; not a claim of exhaustive configuration coverage.
seen=set();queue=collections.deque([b.paths['']]);seen.add(b.paths[''])
while queue:
    x=queue.popleft();y=b.walk_next.get((x,None))
    while y is not None:
        if y not in seen:seen.add(y);queue.append(y)
        y=b.walk_next.get((x,y))
print('CONNECTIVITY',json.dumps({'available_sources':len(b.address_source)-1,'reachable_from_root':len((set(b.address_source)-{0})&seen),'not_connected':len((set(b.address_source)-{0})-seen)}),flush=True)
assert not ((set(b.address_source)-{0})-seen)
ok('Every admitted association is reachable through recorded relationships in the measured graph')
assert new.replay(b.records).records==snapshot(b)
ok('1024-tick deterministic structural replay')
# Bounded persistence, including graph cursor, pending traversal and witness imprints.
c=build(new);c.event('ordered',[64]);f=frontier(c);paths=dict(c.paths)
c.event('catchup',[16]);assert frontier(c)==f and c.paths==paths
ok('Manual catch-up does not advance the primitive frontier')
with tempfile.TemporaryDirectory() as td:
    path=str(pathlib.Path(td)/'archive.json');new.save(c,path);d=new.load(path)
    assert d.records==c.records and d.walk_edges==c.walk_edges and d.walk_next==c.walk_next
    assert d.walk_expanders==c.walk_expanders and d.walk_parked==c.walk_parked and d.shape_frontiers==c.shape_frontiers
    trial=next(r for r in c.archives['shape_trials'] if 'walk_witness' in r['data'])
    for family in ('characters','discoveries'):
        db=new.witness_db(path,family)
        row=db.execute('SELECT payload FROM witness WHERE gid=?',(trial['gid'],)).fetchone();assert json.loads(row[0])==trial
        db.close()
    sheet=new.historical_sheet(d,path,trial['gid'])
    assert any(r['identity']['gid']==trial['gid'] for r in sheet['witnessed_relationship_traversals'])
    c.event('ordered',[64]);d.event('ordered',[64]);assert snapshot(c)==snapshot(d)
    assert c.walk_edges==d.walk_edges and c.walk_expanders==d.walk_expanders
    ok('Bounded save/load, original timestamp witness copies, discovery-sheet history and deterministic continuation')
# Check original multiplication-specific mechanism unchanged: deliberately not Fix 2.
assert new.Engine._propose_repeat.__code__.co_code==old.Engine._propose_repeat.__code__.co_code
assert hashlib.sha256(p.read_bytes()).hexdigest()==h
ok('Stage 15 original source unchanged; Stage 15 multiplication-specific substitution retained for Fix 2')
print('LIMITS: No autonomous provisional candidates in 1024 ticks; no claim of exhaustive graph traversal or learned optimiser. Persistence tested on bounded workload. Other schedulers and mathematical observers unchanged.',flush=True)
