#!/usr/bin/env python3
"""Independent regression and structural arithmetic checks; no live archives edited."""
import copy, collections, itertools, pathlib, tempfile, random, subprocess, sys
import eie_foundation_v0_6_stage1 as old
import eie_foundation_v0_6_stage2 as m

def ok(t):print('PASS',t,flush=True)
def state(s):return m.DIRECTIONS.index(s[0]),complex(len(s[1])-len(s[3]),len(s[2])-len(s[4]))
def value(e,g):return state(e.records[g-1]['data']['state'])[1]
def oracle(recipe):
    d=0;v=0j
    for a in recipe:
        if a=='I':d=(d+1)%4
        else:v+=(1,1j,-1,-1j)[d]
    return d,v

def fail(f,*args):
    try:f(*args)
    except ValueError:return
    raise AssertionError('Expected rejection')

n=0
for k in range(13):
    for acts in itertools.product('SI',repeat=k):
        s=m.ROOT
        for a in acts:s=m.I(s) if a=='I' else m.S(s)[0]
        assert state(s)==oracle(acts);n+=1
ok(f'{n} exhaustive S/I paths against independent numeric oracle (test only)')

legacy=old.Engine();legacy.event('ordered',[64]);legacy.event('ordered',[64]);prefix=copy.deepcopy(legacy.records)
e=m.Engine();e.event('ordered',[64]);e.event('ordered',[64]);assert [m.structural_record(r) for r in e.records]==[m.structural_record(r) for r in prefix]
ok(f'unchanged pre-activation structural history: {len(prefix)} records')
with tempfile.TemporaryDirectory() as tmp:
    a=pathlib.Path(tmp)/'old.json'; b=pathlib.Path(tmp)/'new.json';old.save(legacy,str(a)); raw=a.read_bytes()
    e=m.load(str(a));e.event('zero-enable',[]);e.event('zero-work',[128]);e.event('zero-work',[256]);assert e.records[:len(prefix)]==prefix
    m.save(e,str(b));e=m.load(str(b));assert a.read_bytes()==raw and e.records[:len(prefix)]==prefix
    ok('old archive copied, original byte-identical, old IDs/stamps/hashes preserved; active state reloads')
    # Unassociated identity can bind numerical zero, a path, or a role, then release.
    e.event('zero-open',['*']);slot=e.archives['zero_slots'][-1]['gid'];assert slot not in e.zero_active
    root=e.paths['']; e.event('zero-bind',[slot,root]); binding=e.records[e.zero_active[slot]-1]['data'];assert binding['source_record']==root
    assert slot in e.zero_active and e.records[slot-1]['data']['initial_association'] is None
    before=len(e.records);fail(e.event,'zero-bind',[slot,e.paths['S']]);assert len(e.records)==before
    e.event('zero-release',[slot]);assert slot not in e.zero_active
    e.event('zero-bind',[slot,e.paths['S']]);e.event('zero-release',[slot]);e.event('zero-bind',[slot,e.roles['add']]);
    m.save(e,str(b));e=m.load(str(b));assert e.records[e.zero_active[slot]-1]['data']['association_family']=='roles'
    e.event('zero-release',[slot]);assert slot not in e.zero_active
    e.event('zero-open',['paths']);typed=e.archives['zero_slots'][-1]['gid'];fail(e.event,'zero-bind',[typed,e.roles['add']]);
    assert typed not in e.zero_active
    ok('unassociated vs numeric zero, bind/release/rebind across value and role, type rejection, occupied-slot rejection, active binding survives reload')
    product=next(r for r in e.archives['relations'] if r['data']['kind']=='multiplication')
    e.event('zero-reuse',[product['gid']]);assert e.archives['zero_returns'][-1]['data']['returned_paths']
    ok('verified generic return of multiplication record and referenced root paths')
    # One bounded tick at a time: return slots can remain unresolved across events.
    pending=False
    for _ in range(96):
        e.event('zero-work',[1])
        if e.zero_apply_active is not None:
            slotid=e.zero_apply_active[4];assert slotid not in e.zero_active;pending=True;break
    assert pending
    m.save(e,str(b));f=m.load(str(b));assert f.zero_apply_active==e.zero_apply_active
    f.event('zero-work',[128]);e.event('zero-work',[128]);assert [m.structural_record(r) for r in f.records]==[m.structural_record(r) for r in e.records]
    ok('genuinely unresolved application persisted across save/reload and resumed identically')
    # Source order, anchor mask, association matches actual relation; no invented results.
    candidates=collections.defaultdict(set)
    for r in e.archives['zero_bindings']:
        d=r['data'];s=e.records[d['slot_record']-1]['data']
        if s['mode']!='relation':continue
        w=e.records[d['relation_witness']-1]['data']; fields=w['operand_paths']+[w['result_path']]
        if w.get('remainder_path') is not None:fields.append(w['remainder_path'])
        h=s['positions'].index(s['unresolved_position']);assert s['anchor_states'][h] is None and fields[h]==d['candidate_path']
        assert s['anchor_states']==[None if j==h else e.records[g-1]['data']['state'] for j,g in enumerate(fields)]
        candidates[d['slot_record']].add(value(e,fields[h]))
    varied=[k for k,v in candidates.items() if len(v)>1];assert varied and 'variable' in e.roles
    ok(f'{len(varied)} exact-anchor slots received multiple distinct numerical candidates (not just orientations)')
    new_paths=0
    for r in e.archives['zero_applications']:
        d=r['data'];s=e.records[d['slot_record']-1]['data'];ret=e.records[d['return_record']-1]['data']
        l,rr=d['operand_paths'];p=d['result_path'];assert l in ret['returned_paths'];assert value(e,l)+value(e,rr)==value(e,p)
        assert s['anchor_states'][-1] is None and r['gid']>d['slot_record']
        assert e.records[d['binding_record']-1]['data']['candidate_path']==p
        if p>d['slot_record']:new_paths+=1
    assert new_paths
    ok(f'{len(e.archives["zero_applications"])} actual returned-recipe applications; {new_paths} produced a path first recorded after slot opening')
    for recipe,s in e.states.items():assert state(s)==oracle(recipe)
    for r in e.archives['relations']:
        d=r['data'];k=d['kind'];v=[value(e,g) for g in d['operand_paths']];z=value(e,d['result_path']) if d['result_path'] is not None else None
        if k in ('addition','group','difference','slot','repeat'):assert sum(v)==z,(r,v,z)
        elif k=='subtraction':assert v[0]-v[1]==z
        elif k=='multiplication':assert v[0]*v[1]==z
        elif k in ('division','inverse_split'):assert v[1]!=0 and z*v[1]==v[0]
        elif k=='remainder':assert z*v[1]+value(e,d['remainder_path'])==v[0]
        elif k=='deadlock':assert v[1]==0 and z is None
    for r in e.records:
        assert all(0<g<r['gid'] for g in m.references(r)),r
    ok(f'{len(e.paths)} paths and {len(e.archives["relations"])} relations checked against independent oracle; all typed references point backward')
    m.replay(e.records);ok('full active deterministic replay')
    obj={'version':m.VERSION,'count':len(e.records),'head':e.records[-1]['hash'],'records':copy.deepcopy(e.records)}
    missing=e.archives['zero_bindings'][20:30]+e.archives['zero_applications'][5:15];ids={r['gid'] for r in missing};obj['records']=[r for r in obj['records'] if r['gid'] not in ids];random.Random(6).shuffle(obj['records'])
    rec=m.recover_preview(obj);assert rec['missing_structural_records']==[m.structural_record(r) for r in sorted(missing,key=lambda r:r['gid'])]
    ok('Stage 1 recovery reconstructed 20 missing active-Z0 structural records from shuffled storage')
    print('FINAL',len(e.records),'records;',len(e.archives['zero_slots']),'slots;',len(e.archives['zero_bindings']),'bindings;',len(e.archives['zero_releases']),'releases;',len(e.zero_return_seen),'returned paths; relation backlog',len(e.archives['relations'])-e.zero_cursor)
print('DONE all assertions passed')
