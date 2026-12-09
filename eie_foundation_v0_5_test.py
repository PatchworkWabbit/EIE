#!/usr/bin/env python3
"""Independent arithmetic oracle and structural/regression checks. Never edits phone archives."""
import contextlib,copy,io,itertools,json,pathlib,random,tempfile,time,collections
import eie_foundation_v0_5 as m
import eie_foundation_v0_4 as old

def ok(s): print('PASS '+s,flush=True)
def capture(f,*args):
    out=io.StringIO()
    with contextlib.redirect_stdout(out):f(*args)
    return out.getvalue()
def oracle(recipe):
    d=0;z=0j;directions=(1,1j,-1,-1j)
    for a in recipe:
        if a=='I':d=(d+1)%4
        else:z+=directions[d]
    return d,z

def state(s):return m.DIRECTIONS.index(s[0]),complex(len(s[1])-len(s[3]),len(s[2])-len(s[4]))
def value(e,g):return state(e.records[g-1]['data']['state'])[1]
def kinds(e):return collections.Counter(r['data']['kind'] for r in e.archives['relations'])
def check(e):
    for recipe,s in e.states.items():assert state(s)==oracle(recipe),(recipe,s)
    for r in e.archives['relations']:
        d=r['data'];kind=d['kind'];v=[value(e,g) for g in d['operand_paths']];g=d['result_path'];z=value(e,g) if g is not None else None
        if kind in ('addition','group','difference'):assert sum(v)==z,(r,v,z)
        elif kind=='subtraction':assert v[0]-v[1]==z,(r,v,z)
        elif kind=='multiplication':assert v[0]*v[1]==z,(r,v,z)
        elif kind in ('division','inverse_split'):assert v[1]!=0 and z*v[1]==v[0],(r,v,z)
        elif kind=='remainder':assert z*v[1]+value(e,d['remainder_path'])==v[0],(r,v,z)
        elif kind=='repeat':assert sum(v)==z,(r,v,z)
        elif kind=='deadlock':assert v[1]==0 and z is None
        elif kind=='approach':assert z is None and value(e,d['approach_target'])==0
        elif kind=='slot':assert sum(v)==z,(r,v,z)
        if kind in ('addition','subtraction','multiplication','division'):
            assert d['operator_record']<r['gid'] and d['zero_slot']==e.paths['']
        for ref in m.references(r):assert 0<ref<r['gid'],(r,ref)
        if g is not None:assert e.paths[d['result_recipe']]==g
    for r in e.archives['primitives']:
        d=r['data'];a,b=state(d['before']),state(d['after']);assert (b==((a[0]+1)%4,a[1]) if d['action']=='I' else b==(a[0],a[1]+(1,1j,-1,-1j)[a[0]]))

n=0
for k in range(13):
    for acts in itertools.product('SI',repeat=k):
        s=m.ROOT
        for a in acts:s=m.I(s) if a=='I' else m.S(s)[0]
        assert state(s)==oracle(acts);n+=1
ok(f'{n} exhaustive S/I paths against independent complex oracle')
rng=random.Random(505)
for _ in range(200):
    acts=rng.choices('SI',k=200);s=m.ROOT
    for a in acts:s=m.I(s) if a=='I' else m.S(s)[0]
    assert state(s)==oracle(acts)
ok('200 random 200-action paths')
start=time.perf_counter();e=m.Engine();e.event('ordered',[128]);elapsed=time.perf_counter()-start
check(e);c=kinds(e)
ok(f'fresh 128 work ticks: {len(e.records)} records, {len(e.paths)} paths, {len(e.archives["cycles"])} cycles, {elapsed:.3f}s')
print('RELATIONS',dict(sorted(c.items())),flush=True)
assert all(c[k] for k in ('addition','subtraction','multiplication','division','slot','tangent','deadlock','approach','difference','group','remainder'))
assert all(x in e.roles for x in ('add','subtract','multiply','divide','full_turn','split','merge','slot_relation'))
assert set(r['data']['symbol'] for r in e.archives['operators'])==set('+-*/')
assert any(r['data']['notation']=='4I 0S' for r in e.archives['compressions'])
assert e.archives['compressions'][0]['gid']<next(r['gid'] for r in e.archives['primitives'] if r['data']['action']=='S')
prev=None
for n,r in enumerate(e.archives['cycles']):
    d=r['data'];assert d['units']=='1'*n
    paths=[e.records[g-1]['data']['recipe'] for g in d['cycle_paths']]
    assert paths==[('IIIIS'*n)+('I'*k) for k in range(5)]
    assert [state(e.states[p]) for p in paths]==[(k%4,complex(n)) for k in range(5)]
    assert [value(e,g) for g in d['source_paths']]==[n,n*1j,-n,-n*1j]
    if prev is not None:assert e.counters['1'*n]>prev
    prev=r['gid']
assert all((d,'','','','') in e.operand_by_state for d in m.DIRECTIONS)
assert len(e.operand_recipes)==len(e.operand_by_state)==len(e.archives['operands_all'])
ok('literal continuous four-I backbone; counter promotion after prior cycle; four independent rays per magnitude; oriented operands remain distinct')
prod={(value(e,d['operand_paths'][0]),value(e,d['operand_paths'][1]),value(e,d['result_path'])) for r in e.archives['relations'] if (d:=r['data'])['kind']=='multiplication'}
for a,b in itertools.product((1,-1,1j,-1j,2,-2,2j,-2j),repeat=2):assert (a,b,a*b) in prod,(a,b)
for a in (1,-1,1j,-1j,2,-2,2j,-2j):assert (a,0,0) in prod and (0,a,0) in prod
ok('all 64 ordered products of signed/imaginary units and twos; zero on both sides')
# Observers must not execute primitives while recognizing existing ray records.
S,I=m.S,m.I
try:
    def forbidden(*args,**kwargs):raise AssertionError('observer executed primitive')
    m.S=m.I=forbidden
    e._observe_rays()
    before=copy.deepcopy(e.records)
    for q in ('0','0+','i0','-2','i','2+3i'):
        capture(m.navigation,e,q);out=capture(m.navigation,e,q,'all');assert 'END ALL' in out
    for cmd in (['ordered'],['number','0'],['trace','1']):capture(m.debug_lookup,e,cmd)
    assert before==e.records
finally:m.S,m.I=S,I
ok('ray recognition and number/debug lookup require no new primitive executions')
# Verify every explicit matching relation appears in uncapped full lookup.
for q in ('0','i','-2','4'):
    xy,ori=m.number_query(q);_,ids=m.ArchiveIndex(e).direct(q)
    for r in e.archives['relations']:
        d=r['data'];refs=d['operand_paths']+[d['result_path'],d.get('remainder_path'),d.get('approach_target')]
        if any(g is not None and m.coordinates(e.records[g-1]['data']['state'])==xy for g in refs):assert r['gid'] in ids,(q,r)
ok('NUMBER all includes matching new result, operand, remainder and approach records')
m.replay(e.records);ok('fresh deterministic replay')
# Work slice size must not change discovery order, recipes or pending cursor.
f=m.Engine();f.event('ordered',[64]);f.event('ordered',[64]);assert f.states==e.states
assert kinds(f)==kinds(e) and f.ordered_spine==e.ordered_spine and (f.pair_shell,f.pair_offset)==(e.pair_shell,e.pair_offset)
check(f);ok('128 ticks equal two 64-tick slices in paths, relation counts and cursors')
# Old exact v0.4 prefix, including old scheduler, remains immutable.
legacy=old.Engine();legacy.event('run',[4,64,7]);legacy.event('explore',[5,16]);prefix=copy.deepcopy(legacy.records)
with tempfile.TemporaryDirectory() as tmp:
    a=pathlib.Path(tmp)/'v4.json';b=pathlib.Path(tmp)/'v5.json';old.save(legacy,str(a));original=a.read_bytes()
    migrated=m.load(str(a));assert migrated.records==prefix
    migrated.event('ordered',[64]);check(migrated);m.save(migrated,str(b));loaded=m.load(str(b));assert loaded.records==migrated.records and loaded.records[:len(prefix)]==prefix
    assert a.read_bytes()==original
    stale=m.load(str(b));loaded.event('ordered',[16]);m.save(loaded,str(b))
    try:m.save(stale,str(b));raise AssertionError('stale save accepted')
    except ValueError:pass
    assert m.load(str(b)).records==loaded.records
    ok(f'v0.4 migration, immutable {len(prefix)}-record prefix, reload, continued discovery and stale-write rejection')
print('DONE: all assertions passed')
