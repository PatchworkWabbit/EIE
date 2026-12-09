#!/usr/bin/env python3
"""Independent tests of v0.3. Run beside engine; temporary archives only."""
import copy, itertools, random, tempfile, time, pathlib
import eie_foundation_v0_3 as m
from collections import deque
D=((1,0),(0,1),(-1,0),(0,-1))
def oracle(recipe,state=(0,0,0)):
    d,x,y=state
    for a in recipe:
        if a=='I':d=(d+1)%4
        elif a=='S':x+=D[d][0];y+=D[d][1]
        else:raise AssertionError(a)
    return d,x,y
def decode(st):
    d,p,i,n,j=st
    assert not (p and n) and not(i and j)
    return m.DIRECTIONS.index(d),len(p)-len(n),len(i)-len(j)
def rejects(fn):
    try:fn()
    except ValueError:return
    raise AssertionError('Expected rejection')
def out(msg):print('PASS',msg,flush=True)
def get(e,f,k):return e.records[e.keys[f,k]-1]
def recipe_set(depth):
    return {''.join(x) for n in range(depth+1) for x in itertools.product('SI',repeat=n)}
for r in recipe_set(12):
    st=m.ROOT
    for a in r:st=m.S(st)[0] if a=='S' else m.I(st)
    assert decode(st)==oracle(r)
out('8191 exhaustive S/I routes against independent arithmetic oracle')
rng=random.Random(173)
for _ in range(200):
    r=''.join(rng.choices('SI',k=200)); st=m.ROOT
    for a in r:st=m.S(st)[0] if a=='S' else m.I(st)
    assert decode(st)==oracle(r)
out('200 random 200-action routes')
for a in range(65):
    for b in range(65):
        d=m.regroup('1'*a,'1'*b)
        assert (d is None if not b else (len(d['quotient_units']),len(d['remainder_units']))==divmod(a,b))
out('4225 independent regroup cases')
e=m.Engine(); assert not e.archives['operators']; rejects(lambda:e.event('multiply',['1','1111']))
e.event('run',[4,64,7]); initial_count=len(e.records)
assert e.roles['full_turn'] < min(r['gid'] for r in e.archives['primitives'] if r['data']['action']=='S')
assert [r['data']['orientation'] for r in e.archives['orientations']]==list(m.DIRECTIONS)
out('orientation-first invariant and no calculator event')
# Verify the discovery pass, with only 0..4 paths pre-walked, cannot manufacture 6 or 16.
f=m.Engine();f.count(4); before=(dict(f.paths),len(f.archives['primitives']))
origS,origI=m.S,m.I
def forbidden(*args):raise AssertionError('Observer invoked a primitive')
m.S=m.I=forbidden
try:f.observe_routes()
finally:m.S,m.I=origS,origI
assert before==(f.paths,len(f.archives['primitives']))
assert ('products',m.canonical(['11','111'])) not in f.keys
assert ('products',m.canonical(['1111','1111'])) not in f.keys
assert ('products',m.canonical(['11','11'])) in f.keys
out('observer invokes no primitive and cannot invent products for unreached targets')
# Four equivalences refer to exactly one existing path, not four answers.
target=e.paths['SSSS']; p=get(e,'products',m.canonical(['1','1111'])); q=get(e,'products',m.canonical(['11','11']))
a=e.records[e.records[p['data']['observation']-1]['data']['addition_route']-1]
assert a['data']['blocks']==['1']*4 and a['data']['target_path']==target==p['data']['path']==q['data']['path']
comp=next(r for r in e.archives['compressions'] if r['data']['path']==target)
assert comp['data']['notation']=='4S' and comp['data']['literal_score']=='1S1S1S1S0I'
assert comp['data']['tokens'][0]['counter']==e.counters['1111']
assert a['gid']<e.keys['operators','*']<p['gid']
assert get(e,'splitters','00404')['data']['expanded']=='00111101111'
assert get(e,'mergers','raw-digit-join')['data']['symbols']=='44'
out('4S = 1S1S1S1S0I = 1+1+1+1 = 1*4 = 2*2; same path; splitter and merger preserved')
for p in e.archives['products']:
    d=p['data']; obs=e.records[d['observation']-1]; path=e.records[d['path']-1]
    assert path['gid']<obs['gid']<p['gid'] and d['operator']<p['gid']
    assert len(d['block'])*len(d['repeat_units'])==len(d['result_units'])
    assert path['data']['recipe']==d['expanded_recipe']
    if not obs['data']['zero_case']:
        ar=e.records[obs['data']['addition_route']-1]; assert ar['gid']<obs['gid'] and ar['data']['target_path']==d['path']
for b in e.counters:
    for a,c in [('',b),(b,'')]:assert get(e,'products',m.canonical([a,c]))['data']['path']==e.paths['']
role=e.records[e.roles['multiply']-1];w=e.records[role['data']['evidence']-1]; assert w['family']=='repeat_observations' and w['data']['repeat_units'].startswith('11') and not w['data']['zero_case']
assert w['gid']<role['gid']<e.keys['operators','*']
out(f'{len(e.archives["products"])} initial observed product routes; zero on either side; operator earned after witness')
# More count paths unlock new slot compositions; original record IDs unchanged.
old=copy.deepcopy(e.records);e.event('run',[5,0,7]);assert e.records[:len(old)]==old
r=get(e,'expression_slots',m.canonical(['+','1111','1',e.paths['SSSSS']]))
assert r['data']['compressed_locks']==['4S','1S'] and r['data']['expanded_recipe']=='SSSSS'
out('4S lock followed by 1S lock -> 5S; old path IDs and records preserved')
# Independently enumerate every gap recipe, including duplicate end states.
for n in range(20):
    left,right=[''.join(rng.choices('SI',k=rng.randrange(5))) for _ in range(2)];depth=rng.randrange(6)
    e.event('slot',[left,right,depth]);d=get(e,'slots',m.canonical([left,right,depth]))['data'];rs=recipe_set(depth)
    expected={g for g in rs if oracle(left+g)==oracle(right)}
    assert {c['gap_recipe'] for c in d['closures']}==expected
    assert len(d['tested_paths'])==len(rs)
    assert {e.records[t['gap_path']-1]['data']['recipe'] for t in d['tested_paths']}==rs
    assert d['gap_initial']==list(m.ROOT)
    assert all(e.records[c['path']-1]['data']['recipe']==left+c['gap_recipe'] for c in d['closures'])
out('20 exhaustive bounded gap searches; all closures retained including coincident states')
assert len(e.archives['path_index'])==len(e.paths)
assert all(decode(r['data']['state'])==oracle(r['data']['recipe']) for r in e.archives['path_index'])
assert e.states['']==e.states['IIII'] and e.paths['']!=e.paths['IIII']
assert all(r['gid']==r['z0_tick'] and r['stamp']['wall_ns']>0 for r in e.records)
out('every recorded raw path indexed; alternate equal-state paths and stamps retained')
# Wanted search initially unresolved then closed by new bound.
e.event('slot',['SS','I',1]);w=[r for r in e.archives['wanted'] if r['data']['status']=='requested'];assert w
# Existing closure can already resolve same relation; independent test for newly found.
z=m.Engine();z.event('slot',['SS','I',1]);assert not any(r['data']['status']=='found' for r in z.archives['wanted']);z.event('slot',['SS','I',7]);assert any(r['data']['status']=='found' for r in z.archives['wanted'])
out('wanted archive unresolved -> resolved at wider bound')
# Stress maximum bounded run, replay and persistent stale writer protection.
t=time.perf_counter(); large=m.Engine();large.event('run',[16,1000,8]); elapsed=time.perf_counter()-t
assert all(len(r['data']['block'])*len(r['data']['repeat_units'])==len(r['data']['result_units']) for r in large.archives['products'])
out(f'max configured run: {len(large.records)} records, {len(large.paths)} paths, {len(large.archives["products"])} observed products, {elapsed:.3f}s')
m.replay(large.records);m.replay(e.records)
with tempfile.TemporaryDirectory() as tmp:
    p=str(pathlib.Path(tmp)/'test.json');m.save(e,p);a=m.load(p);b=m.load(p);b.event('run',[6,0,3]);m.save(b,p);rejects(lambda:m.save(a,p));assert m.load(p).records==b.records
    damaged=copy.deepcopy(b.records);damaged[-1]['data']['tampered']=True;rejects(lambda:m.replay(damaged))
out('full deterministic replay, save/reload, stale-writer rejection, tamper rejection')
print('DONE; all assertions passed',flush=True)
