#!/usr/bin/env python3
"""Master identity, real pattern descendants, original I/S and persistence checks."""
import hashlib,json,tempfile,pathlib
import eie_foundation_v0_6_stage13 as m
import eie_foundation_v0_6_stage12 as old

def build(mod):
    e=mod.Engine()
    for c in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable'):e.event(c,[])
    return e

def ok(s):print('PASS',s,flush=True)
def structural(e):return [m.structural_record(r) for r in e.records]
def master_frontier(e):return (e.ordered_units,e.ordered_turn,e.ordered_spine,e.ordered_stage,e.ordered_lane)
def full_frontier(e):return (master_frontier(e),dict(e.paths),dict(e.states))
p=pathlib.Path(old.__file__);original=hashlib.sha256(p.read_bytes()).hexdigest()
e=build(m);a=build(old)
for _ in range(3):e.event('ordered',[256]);a.event('ordered',[256])
b=m.backlog_status(e)
print('AUTONOMOUS',json.dumps({'ticks':768,'records':len(e.records),'paths':len(e.paths),'stage12_paths':len(a.paths),'cycles':len(e.archives['cycles']),'stage12_cycles':len(a.archives['cycles']),**b}),flush=True)
assert master_frontier(e)==master_frontier(a)
assert [r['data']['expanded_recipe'] for r in e.archives['cycles']]==[r['data']['expanded_recipe'] for r in a.archives['cycles']]
ok('master frontier and all 40 continuous backbone cycle recipes match Stage 12')
assert e.master_identity==e._origin_plane(e.paths[''])
prev=None
for r in e.archives['master_visits']:
    d=r['data'];assert d['master_identity']==e.master_identity and d['master_previous']==prev
    source=e._existing(d['master_event']);assert source['family'] in ('work','cycles')
    if source['family']=='cycles':assert d['master_counter']==e.counters[source['data']['units']]
    assert all(g<r['gid'] for g in m.references(r));assert r['gid'] in e.address_source
    prev=r['gid']
ok('master records form a continuous stamped chain linked to real orientation visits and cycle counters')
for r in e.archives['pattern_contexts']:
    d=r['data'];assert e._existing(d['pattern_source'])['family']=='traversal_patterns'
    pat=e._existing(d['pattern_source'])['data'];assert d['pattern_occurrences']==[pat['pattern_first'],pat['pattern_repeat']]
    assert all(g<r['gid'] for g in m.references(r));assert r['gid'] in e.address_source
    if d['pattern_context'] is None:assert d['pattern_anchor'] is None;continue
    s=e._existing(d['pattern_context']);anchor=d['pattern_anchor'];t=e._existing(pat['pattern_first'])['data']
    assert anchor in t['traversal_inputs']+t['traversal_outputs'];assert s['data']['origin_plane']==e._origin_plane(anchor)
    assert s['data']['pattern_source']==d['pattern_source']
    assert any(q['data']['slot_record']==s['gid'] and q['data']['source_record']==d['pattern_source'] and q['data']['returned_paths']==[anchor] for q in e.archives['zero_returns'])
ok('every descendant uses an actual repeated-route path endpoint and returns the pattern through Z0')
vis=[r for r in e.archives['expression_visits'] if r['data']['expression_context'] in e.pattern_context_by_slot]
cyc=[r for r in e.archives['expression_cycles'] if r['data']['expression_context'] in e.pattern_context_by_slot]
assert vis and cyc
for c in cyc:
    d=c['data'];rs=[e._existing(g)['data'] for g in d['expression_visits']]
    assert [r['local_turn'] for r in rs]==['','I','II','III','IIII']
    spine=rs[0]['expanded_recipe'];assert [r['expanded_recipe'] for r in rs]==[spine+t for t in ('','I','II','III','IIII')]
    assert d['expanded_recipe']==spine+'IIII'
    ctx=next(q for q in e.expression_queue if q['slot']==d['expression_context']);assert ctx['spine'].startswith(d['expanded_recipe']+'S')
children=sum(r['data']['pattern_parent_context'] in e.pattern_context_by_slot for r in e.archives['pattern_contexts']);assert children>0
print('PATTERN_DETAIL',json.dumps({'child_context_records':children,'first_completed_cycle':cyc[0]['gid'],'first_cycle_turns':['','I','II','III','IIII']}),flush=True)
ok('inherited pattern I cycle completed, next local S scheduled only after full turn; child-pattern provenance present')
assert m.replay(e.records).records==structural(e);ok('full 768-tick deterministic replay')
w=build(m);w.event('ordered',[64]);before=full_frontier(w);w.event('catchup',[8]);assert full_frontier(w)==before
ok('manual catchup digests knowledge without changing any S/I paths or master frontier')
with tempfile.TemporaryDirectory() as td:
    path=str(pathlib.Path(td)/'archive.json');m.save(w,path);r=m.load(path)
    assert r.records==w.records and m.master_sheet(r)==m.master_sheet(w)
    assert r.pattern_seed_cursor==w.pattern_seed_cursor and r.pattern_seed_seen==w.pattern_seed_seen and list(r.expression_queue)==list(w.expression_queue)
    rec=next(q for q in r.archives['pattern_contexts'] if q['data']['pattern_context'] is not None);g=rec['gid'];slot=rec['data']['pattern_context']
    for kind in ('characters','discoveries'):
        db=m.witness_db(path,kind);row=db.execute('SELECT payload FROM witness WHERE gid=?',(g,)).fetchone();assert json.loads(row[0])==rec
        row=db.execute('SELECT snapshot FROM imprint WHERE owner=? AND event=? AND peer=?',(g,g,slot)).fetchone();assert json.loads(row[0])==m.stamped_id(r._existing(slot));db.close()
    root=m.historical_sheet(r,path,r.master_identity,True);assert root['master_exploration']==m.master_sheet(r)
    child=m.historical_sheet(r,path,slot,True);assert any(x['identity']['gid']==g for x in child['pattern_exploration_history'])
    w.event('ordered',[16]);r.event('ordered',[16]);assert structural(w)==structural(r) and full_frontier(w)==full_frontier(r)
    m.save(r,path);assert m.load(path).records==r.records
    ok('bounded save/load/resume preserves master, local frontier, stamped reciprocal witnesses and deterministic continuation')
assert hashlib.sha256(p.read_bytes()).hexdigest()==original;ok('Stage 12 source unchanged')
print('DONE: inherited local exploration and master tracking only; no automatic optimiser, general law, infinity proof or mixed product claimed.',flush=True)
