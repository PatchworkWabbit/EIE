"""Independent stress tests; reads engine, never modifies it or its archive."""
import importlib.util, pathlib, itertools, random, time, copy, tempfile, json
from collections import deque
p=pathlib.Path(__file__).with_name('eie_foundation_v0_1.py')
spec=importlib.util.spec_from_file_location('eie',p); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
D=((1,0),(0,1),(-1,0),(0,-1))
def oracle(recipe, state=(0,0,0)):
    d,x,y=state
    for a in recipe:
        if a=='I': d=(d+1)%4
        else: x+=D[d][0]; y+=D[d][1]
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
n=0
for k in range(13):
    for r in itertools.product('SI',repeat=k):
        st=m.ROOT
        for a in r: st=m.I(st) if a=='I' else m.S(st)[0]
        assert decode(st)==oracle(r),r
        n+=1
print('PASS exhaustive S/I paths:',n,flush=True)
rng=random.Random(173)
for _ in range(200):
    r=''.join(rng.choices('SI',k=200));st=m.ROOT
    for a in r:st=m.I(st) if a=='I' else m.S(st)[0]
    assert decode(st)==oracle(r)
print('PASS random 200-action walks: 200',flush=True)
e=m.Engine();e.event('run',[4,64,7]);first=copy.deepcopy(e.records)
for _ in range(100):
    a,b=[''.join(rng.choices('SI',k=rng.randrange(8))) for i in range(2)]; depth=rng.randrange(13)
    e.event('slot',[a,b,depth]); key=m.canonical([a,b,depth]);d=e.records[e.keys['slots',key]-1]['data'];expected=shortest(oracle(a),oracle(b),depth)
    assert (None if d['closure'] is None else len(d['closure']['gap_recipe']))==expected,(a,b,depth,d)
print('PASS 100 random bounded slot searches vs independent shortest-path oracle',flush=True)
for a in range(65):
    for b in range(65):
        r=m.regroup('1'*a,'1'*b)
        assert (r is None if b==0 else (len(r['quotient_units']),len(r['remainder_units']))==divmod(a,b))
print('PASS 4225 split/regroup cases incl zero divisors',flush=True)
t=time.perf_counter();large=m.Engine();large.event('run',[16,1000,12]);print('PASS max configured run:',len(large.records),'records,',round(time.perf_counter()-t,3),'s',flush=True)
for p in large.archives['products']:
    d=p['data']; assert len(d['result_units'])==len(d['block'])*len(d['repeat_units'])
print('PASS',len(large.archives['products']),'stored product results',flush=True)
for _ in range(3):large.event('run',[4,0,7])
print('OBS lower extent leaves counter maximum:',max(map(len,large.counters)),flush=True)
t=time.perf_counter(); m.replay(large.records);print('PASS large replay:',len(large.records),'records,',round(time.perf_counter()-t,3),'s',flush=True)
# Known limitations: use isolated copies, never touch actual archive.
fresh=m.Engine();fresh.event('slot',['S','I',4]); print('FAIL orientation-first invariant: fresh slot allows nonzero before orientation records:',len(fresh.archives['orientations']),flush=True)
print('FAIL multiply role is recognition only: role not consulted by product-generation method; no macro execution API',flush=True)
print('FAIL gap begins at left state, not independent Z0, despite gap_initial label',flush=True)
print('FAIL zero-left products absent:',not any(not r['data']['block'] for r in large.archives['products']),flush=True)
# Rehashed historical wall-clock changes cannot be checked against independent time.
r=copy.deepcopy(first);r[10]['stamp']['wall_ns']=0;prev='GENESIS'
for rec in r:
    rec['previous_hash']=prev;rec.pop('hash');rec['hash']=m.digest(rec);prev=rec['hash']
m.replay(r);print('LIMIT replay accepts rehashed wall timestamp change',flush=True)
m.replay(first);m.replay(e.records);print('LIMIT complete-event rollback accepted (old valid prefix indistinguishable without external head)',flush=True)
# direct replay/save of valid prefix and stale writes
with tempfile.TemporaryDirectory() as tmp:
    path=str(pathlib.Path(tmp)/'test.json'); old=m.Engine();old.event('run',[4,64,7]);m.save(old,path); new=m.load(path);new.event('run',[5,64,7]);m.save(new,path); n=len(new.records);m.save(old,path);assert len(m.load(path).records)<n
    print('FAIL stale writer can overwrite newer verified archive:',n,'->',len(old.records),flush=True)
print('DONE',flush=True)
