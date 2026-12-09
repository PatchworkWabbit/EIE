#!/usr/bin/env python3
"""Independent v0.2 regression tests. Run beside engine. Only test temp files are written."""
import importlib.util, pathlib, itertools, random, time, copy, tempfile, json
from collections import deque
p=pathlib.Path(__file__).with_name('eie_foundation_v0_2.py')
spec=importlib.util.spec_from_file_location('eie',p); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
D=((1,0),(0,1),(-1,0),(0,-1))
def oracle(recipe,state=(0,0,0)):
    d,x,y=state
    for a in recipe:
        if a=='I': d=(d+1)%4
        elif a=='S': x+=D[d][0]; y+=D[d][1]
        else: raise ValueError(a)
    return d,x,y
def decode(st):
    d,p,i,n,j=st
    assert not(p and n) and not(i and j)
    return m.DIRECTIONS.index(d),len(p)-len(n),len(i)-len(j)
def shortest(a,b,bound):
    q=deque([(a,0)]); seen={a}
    while q:
        s,k=q.popleft()
        if s==b:return k
        if k==bound:continue
        for action in 'SI':
            t=oracle(action,s)
            if t not in seen:seen.add(t);q.append((t,k+1))
    return None
def rejects(fn):
    try:fn()
    except ValueError:return
    raise AssertionError('Expected rejection')
def rehash(records):
    prev='GENESIS'
    for rec in records:
        rec['previous_hash']=prev;rec.pop('hash',None);rec['hash']=m.digest(rec);prev=rec['hash']
def result(label): print('PASS',label,flush=True)
count=0
for k in range(13):
    for r in itertools.product('SI',repeat=k):
        st=m.ROOT
        for a in r: st=m.I(st) if a=='I' else m.S(st)[0]
        assert decode(st)==oracle(r); count+=1
result(f'{count} exhaustive S/I paths')
rng=random.Random(173)
for _ in range(200):
    r=''.join(rng.choices('SI',k=200));st=m.ROOT
    for a in r:st=m.I(st) if a=='I' else m.S(st)[0]
    assert decode(st)==oracle(r)
result('200 random 200-action walks')
e=m.Engine(); assert [r['data']['orientation'] for r in e.archives['orientations']]==list(m.DIRECTIONS)
rejects(lambda:e.event('multiply',['','']));assert not e.archives['events']
e.event('slot',['S','I',4]); assert max(r['gid'] for r in e.archives['orientations'])<min(r['gid'] for r in e.archives['primitives'] if r['data']['action']=='S')
assert e.roles['full_turn']<min(r['gid'] for r in e.archives['primitives'] if r['data']['action']=='S'); m.replay(e.records)
result('orientation-first invariant on fresh slot; unearned macro rejected')
e.event('run',[4,64,7])
for _ in range(100):
    a,b=[''.join(rng.choices('SI',k=rng.randrange(8))) for i in range(2)]; depth=rng.randrange(13)
    e.event('slot',[a,b,depth]); d=e.records[e.keys['slots',m.canonical([a,b,depth])]-1]['data'];expected=shortest(oracle(a),oracle(b),depth)
    assert d['gap_initial']==list(m.ROOT)
    assert d['gap_origin_path']==e.paths['']
    assert d['tested_paths'][0]=={'gap_path':e.paths[''],'application_path':e.paths[a]}
    assert (None if d['closure'] is None else len(d['closure']['gap_recipe']))==expected
    for t in d['tested_paths']:
        root=e.records[t['gap_path']-1]['data']; applied=e.records[t['application_path']-1]['data'];g=root['recipe']
        assert decode(root['state'])==oracle(g) and applied['recipe']==a+g
        assert decode(applied['state'])==oracle(a+g)
    if d['closure']:
        c=d['closure'];assert decode(c['gap_state'])==oracle(c['gap_recipe']);assert decode(e.records[c['path']-1]['data']['state'])==oracle(b)
result('100 independent zero-root slot searches vs shortest-path oracle')
for a in range(65):
    for b in range(65):
        r=m.regroup('1'*a,'1'*b)
        assert (r is None if b==0 else (len(r['quotient_units']),len(r['remainder_units']))==divmod(a,b))
result('4225 split/regroup cases including zero divisors')
t=time.perf_counter(); large=m.Engine();large.event('run',[16,1000,12]);elapsed=time.perf_counter()-t
result(f'max configured run: {len(large.records)} records, {elapsed:.3f} s')
for p in large.archives['products']:
    d=p['data'];assert len(d['result_units'])==len(d['block'])*len(d['repeat_units'])
    if d['method']=='earned_macro':
        macro=large.records[d['macro']-1];assert macro['family']=='macros' and macro['data']['role']==large.roles['multiply']<macro['gid']<p['gid'];assert macro['data']['result_units']==d['result_units']
assert len(large.archives['products'])==17*17
assert all(('products',m.canonical(['','1'*b])) in large.keys for b in range(17))
assert all(('products',m.canonical(['1'*b,''])) in large.keys for b in range(17))
result('289 product results incl both zero operands; earned macro dependencies')
for op,expected in [('add',7),('subtract',-1),('multiply',12)]:
    e.event(op,['111','1111']); macro=e.records[e.keys['macros',m.canonical([op,'111','1111'])]-1]['data'];path=e.records[macro['path']-1]['data'];assert decode(path['state'])[1:]==(expected,0);assert macro['role']==e.roles[op]
result('reusable addition, subtraction and multiplication commands')
# Intercept actual calls; make sure all of them reach Z0, including internal split and query.
origS,origI=m.S,m.I; observed=[]
def tracedS(state):
    out=origS(state);observed.append(('S',list(state),list(out[0]),out[1]));return out
def tracedI(state):
    out=origI(state);observed.append(('I',list(state),list(out),False));return out
m.S,m.I=tracedS,tracedI
try:
    tr=m.Engine();tr.event('run',[4,64,7]);tr.event('want',['S'*40]);tr.event('multiply',['111','11'])
finally:m.S,m.I=origS,origI
actual=[(d['action'],d['before'],d['after'],d['cancelled']) for d in (r['data'] for r in tr.archives['primitives'])]
assert actual==observed
result(f'all {len(observed)} intercepted kernel invocations individually stamped in order')
# Wanted resolution and archive records.
w=m.Engine(); w.event('slot',['SS','I',0]);w.event('slot',['SS','I',7]);assert any(r['data']['status']=='found' for r in w.archives['wanted'])
assert any(r['data']['expanded']=='00111101111' for r in large.archives['splitters']);assert any(r['data']['symbols']=='44' for r in large.archives['mergers']); assert all(large.archives[x] for x in ('tangents','deadlocks','approaches','differences','groups'))
result('wanted resolution, 00404 splitter/mergers, tangents, deadlocks, approaches, differences, groups')
t=time.perf_counter();m.replay(large.records);m.replay(e.records);m.replay(tr.records);result(f'full deterministic replay ({len(large.records)} max-run records), {time.perf_counter()-t:.3f} s total')
with tempfile.TemporaryDirectory() as tmp:
    path=str(pathlib.Path(tmp)/'test.json');old=m.Engine();old.event('run',[4,64,7]);m.save(old,path); receipt=m.checkpoint(old.records);new=m.load(path);new.event('run',[5,64,7]);m.save(new,path);latest=m.checkpoint(new.records)
    assert m.verify_checkpoint(new.records,receipt)
    rejects(lambda:m.save(old,path));assert m.checkpoint(m.load(path).records)==latest
    # valid independently generated branch, same/new count, incompatible head
    fork=m.Engine();fork.event('run',[6,64,7]);rejects(lambda:m.save(fork,path));assert m.checkpoint(m.load(path).records)==latest
    # on-disk old valid prefix is rejected if checkpoint survives
    backup=pathlib.Path(path+'.bak').read_bytes();live=pathlib.Path(path).read_bytes();pathlib.Path(path).write_bytes(backup);rejects(lambda:m.load(path));pathlib.Path(path).write_bytes(live)
    # lock must never be silently broken
    pathlib.Path(path+'.lock').touch();rejects(lambda:m.save(new,path));pathlib.Path(path+'.lock').unlink()
    # a completely rehashed wall timestamp can pass replay, but not prior receipt
    r=copy.deepcopy(new.records);r[10]['stamp']['wall_ns']=0;rehash(r);m.replay(r);rejects(lambda:m.verify_checkpoint(r,latest))
    # change actual discovery and rehash; replay must detect it
    r=copy.deepcopy(new.records);r[next(i for i,x in enumerate(r) if x['family']=='products')]['data']['result_units']='111111';rehash(r);rejects(lambda:m.replay(r))
    rejects(lambda:m.verify_checkpoint(old.records,latest))
result('stale writer, divergent branch, disk rollback, lock contention, rehashed discovery tamper and checkpoint mismatch rejected')
print('LIMIT: jointly replacing archive and local receipt remains undetectable without independently retained receipt. Clock authenticity not proven.',flush=True)
print('LIMIT: macro interpreter and recognition conditions supplied; macros compress recipes, not primitive work.',flush=True)
print('DONE',flush=True)
