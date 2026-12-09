#!/usr/bin/env python3
"""Traversal memory wiring tests; no new mathematical rules or target search."""
import hashlib,json,tempfile,pathlib
import eie_foundation_v0_6_stage12 as m
import eie_foundation_v0_6_stage11_audit as old

def build(mod):
    e=mod.Engine()
    for c in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable'):e.event(c,[])
    return e

def ok(s):print('PASS',s,flush=True)
def structural(e):return [m.structural_record(r) for r in e.records]
def frontier(e):return (dict(e.paths),e.ordered_units,e.ordered_turn,e.ordered_spine,e.ordered_stage,e.ordered_lane)
source=pathlib.Path(old.__file__);original=hashlib.sha256(source.read_bytes()).hexdigest()
e=build(m);e.event('ordered',[256]);a=build(old);a.event('ordered',[256])
print('AUTONOMOUS',json.dumps({'records':len(e.records),'paths':len(e.paths),'stage11_paths':len(a.paths),'cycles':len(e.archives['cycles']),'stage11_cycles':len(a.archives['cycles']),'traversals':len(e.archives['traversals']),'patterns':len(e.archives['traversal_patterns']),'unique_repeated_routes':len(e.traversal_pattern_first),'available_sources':len(e.address_source)-1}),flush=True)
assert set(e.paths)==set(a.paths) and e.states==a.states and e.ordered_units==a.ordered_units and e.ordered_turn==a.ordered_turn
ok('256-tick primitive paths, states and genesis counter match Stage 11')
for r in e.archives['traversals']:
    d=r['data'];assert d==e._traversal_observation(e._existing(d['traversal_event']));assert r['gid'] in e.address_source
    assert all(q<r['gid'] for q in m.references(r))
for r in e.archives['traversal_patterns']:
    d=r['data'];p,q=(e._existing(d[k]) for k in ('pattern_first','pattern_repeat'))
    assert p['gid']<q['gid']<r['gid'] and p['data']['traversal_event']!=q['data']['traversal_event']
    assert all(p['data'][k]==q['data'][k] for k in ('kind','traversal_inputs','traversal_outputs'))
    assert r['gid'] in e.address_source
    assert all(q<r['gid'] for q in m.references(r))
ok('every traversal has an actual source event; every repeated route has two matching ordered witnesses; all available through Z0')
assert m.replay(e.records).records==structural(e);ok('full deterministic replay')
w=build(m);w.event('ordered',[64]);before=frontier(w);n=len(w.archives['traversals']);w.event('catchup',[8]);assert frontier(w)==before and len(w.archives['traversals'])>n;ok('manual catch-up logs traversals without advancing or generating paths')
pattern=w.archives['traversal_patterns'][0];g=pattern['gid'];t=w._existing(pattern['data']['pattern_repeat']);ctx=next(r['data']['traversal_context'] for r in w.archives['traversals'] if r['data']['traversal_context'] is not None)
# Actual typed association with a pattern; no optimiser granted.
slot=w._origin_plane(w.paths['']);assert slot not in w.zero_active
w.event('zero-bind',[slot,g]);assert w._existing(w.zero_active[slot])['data']['source_record']==g;w.event('zero-release',[slot]);ok('pattern can be associated and returned through existing Z0 functions')
with tempfile.TemporaryDirectory() as td:
    path=str(pathlib.Path(td)/'archive.json');m.save(w,path);r=m.load(path)
    assert r.records==w.records and r.traversal_first==w.traversal_first and r.traversal_pattern_first==w.traversal_pattern_first
    for kind in ('characters','discoveries'):
        db=m.witness_db(path,kind);row=db.execute('SELECT payload FROM witness WHERE gid=?',(g,)).fetchone();assert json.loads(row[0])==pattern
        peer=pattern['data']['pattern_repeat'];row=db.execute('SELECT snapshot FROM imprint WHERE owner=? AND event=? AND peer=?',(g,g,peer)).fetchone();assert json.loads(row[0])==m.stamped_id(t);db.close()
    cs=m.historical_sheet(r,path,ctx,True);ds=m.historical_sheet(r,path,g,False)
    assert cs['traversal_history'] and any(x['identity']['gid']==g for x in ds['pattern_history'])
    assert ds['optimisation_authority'].startswith('None');ok('character and discovery sheets expose stamped histories; both independent stores retain exact records and imprints')
    w.event('catchup',[4]);r.event('catchup',[4]);assert structural(w)==structural(r) and frontier(r)==before
    m.save(r,path);assert m.load(path).records==r.records;ok('save/load/resume preserves unfinished work and matching traversal/pattern histories')
assert hashlib.sha256(source.read_bytes()).hexdigest()==original;ok('Stage 11 source unchanged')
print('DONE: exact route logging and repeated-route witnesses only; no learned traversal policy, optimiser, general law or mixed product claimed.',flush=True)
