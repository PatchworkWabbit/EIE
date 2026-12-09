#!/usr/bin/env python3
"""Fix 4 tests; Stage 18 needed only for baseline comparison."""
import hashlib,json,pathlib,tempfile
from collections import Counter
import eie_foundation_v0_6_stage18_fix3 as old
import eie_foundation_v0_6_stage19_fix4 as new

def build(m):
    e=m.Engine()
    for c in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable'):e.event(c,[])
    return e

def frontier(e):return e.ordered_units,e.ordered_turn,e.ordered_spine,e.ordered_stage,e.ordered_lane

def structure(e):return [new.structural_record(r) for r in e.records]
def ok(s):print('PASS',s,flush=True)
def path_of(e,g):
    r=e._existing(g);return g if r['family']=='paths' else r['data']['path']

def verify(e):
    returns={(r['data'].get('equivalence_application'),r['data']['source_record']) for r in e.archives['zero_returns']}
    for r in e.archives['equivalence_reuses']:
        d=r['data'];w=e._existing(d['relation_witness']);role,inputs,outputs=e.shape_by_witness[w['gid']]
        assert w['gid']<r['gid'] and w['family']=='relations'
        assert role==d['applied_role'] and outputs==d['application_outputs'] and inputs!=d['application_inputs']
        assert len(inputs)==len(d['application_inputs'])==len(d['equivalence_proofs'])
        for a,b,p in zip(d['application_inputs'],inputs,d['equivalence_proofs']):
            assert p['equivalent_input']==a and p['witness_input']==b
            ap,bp=path_of(e,a),path_of(e,b);ad,bd=e._existing(ap)['data'],e._existing(bp)['data']
            assert ad['state']==bd['state']
            if e._existing(role)['data']['name']=='slot_relation':assert ad['recipe']==bd['recipe']
            ev=[e._existing(q) for q in p['equivalence_witnesses']]
            assert all(q['gid']<r['gid'] for q in ev)
            if a!=b:assert ev
            for x,px in ((a,ap),(b,bp)):
                if x!=px:assert any(q['gid']==x and q['data']['path']==px for q in ev)
            if ap!=bp:
                assert any(q['family']=='feedback' and ((q['data']['path']==ap and bp in q['data']['equivalent_paths']) or (q['data']['path']==bp and ap in q['data']['equivalent_paths'])) for q in ev)
        assert all((r['gid'],p) in returns for p in outputs)
        if d['equivalence_trial'] is not None:assert d['equivalence_trial']<r['gid']
    for r in e.archives['nested_reuses']:
        d=r['data']
        if 'equivalence_application' in d:
            q=e._existing(d['equivalence_application'])
            assert q['family']=='equivalence_reuses' and q['data']['application_outputs']==d['application_outputs']

p=pathlib.Path(old.__file__);h=hashlib.sha256(p.read_bytes()).hexdigest()
a,b=build(old),build(new)
for tick in (256,512,768,1024):
    a.event('ordered',[256]);b.event('ordered',[256]);assert frontier(a)==frontier(b) and a.states==b.states
    verify(b);rows=b.archives['equivalence_reuses']
    print('AUTONOMOUS',json.dumps({'ticks':tick,'paths':len(b.paths),'cycles':len(b.archives['cycles']),'records':len(b.records),'equivalent_reuses':len(rows),'roles':dict(Counter(b._existing(r['data']['applied_role'])['data']['name'] for r in rows)),'exact_shape_applications':len(b.archives['shape_applications']),'nested_equivalent_reuses':sum('equivalence_application' in r['data'] for r in b.archives['nested_reuses'])}),flush=True)
assert b.archives['equivalence_reuses'] and all(r['data']['command'] in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable','ordered') for r in b.archives['events'])
ok('Autonomous equivalent reuse; no manually requested expressions; complete primitive state map and master frontier preserved')
for r in b.archives['equivalence_reuses']:
    d=r['data'];role=b._existing(d['applied_role'])['data']['name'];w=b.shape_by_witness[d['relation_witness']]
    if role=='multiply' and [b._existing(g)['data']['recipe'] for g in w[1]]==['SS','SS']:
        print('EXAMPLE',json.dumps({'application':r['gid'],'trial':d['equivalence_trial'],'witness':d['relation_witness'],'original':[b._existing(g)['data']['recipe'] for g in w[1]],'substituted':[b._existing(g)['data']['recipe'] for g in d['application_inputs']],'output':[b._existing(g)['data']['recipe'] for g in w[2]],'proofs':d['equivalence_proofs']}),flush=True);break
else:print('No 2x2 alias in this run; other multiplication aliases verified',flush=True)
assert new.replay(b.records).records==structure(b)
ok('Full 1024-tick deterministic structural replay, fingerprints and clocks')
c=build(new);c.event('ordered',[128]);c._shape_index_arrivals()
assert c._eq_proof(c.roles['add'],c.paths['I'],c.paths['']) is None
assert c._eq_proof(c.roles['slot_relation'],c.paths['IIIIS'],c.paths['S']) is None
assert c._eq_proof(c.roles['add'],c.paths['IIIIS'],c.paths['S'])
assert c._eq_proof(c.roles['add'],c.paths['S'],c.paths['SS']) is None
assert c._eq_path(c.roles['multiply']) is None
ok('Different orientations, different values and different literal recipes rejected; same full-state feedback accepted for rooted roles')
for family in ('compressions','plane','path_index'):
    role=c.roles['multiply'];w,ins,outs=next((w,ins,outs) for w,(rr,ins,outs) in c.shape_by_witness.items() if rr==role and all(c._existing(g)['data']['recipe']=='SS' for g in ins))
    alias=next(r['gid'] for r in c.archives[family] if r['data']['path']==ins[0]);aa=[alias,ins[1]]
    before=dict(c.paths);f=frontier(c);n=len(c.archives['equivalence_reuses']);c.event('role-apply',[role,*aa]);assert c.paths==before and f==frontier(c)
    rows=c.archives['equivalence_reuses'][n:];assert any(r['data']['application_inputs']==aa and r['data']['relation_witness']==w and r['data']['application_outputs']==outs for r in rows)
    print('REPRESENTATION',family,alias,'witness',w,flush=True)
ok('Manual role reuse accepts existing compression, oriented plane and path-index representations; no path generated')
verify(c)
before=dict(c.paths);f=frontier(c);c.event('catchup',[8]);assert c.paths==before and f==frontier(c);verify(c)
ok('Manual catch-up preserves primitive frontier')
with tempfile.TemporaryDirectory() as td:
    path=str(pathlib.Path(td)/'archive.json');new.save(c,path);d=new.load(path)
    assert c.records==d.records and c.eq_index==d.eq_index and c.eq_nested_waiting==d.eq_nested_waiting and c.eq_seeded==d.eq_seeded
    rec=c.archives['equivalence_reuses'][0]
    for kind in ('characters','discoveries'):
        db=new.witness_db(path,kind);row=db.execute('SELECT payload FROM witness WHERE gid=?',(rec['gid'],)).fetchone();assert json.loads(row[0])==rec
        owner=rec['data']['equivalence_context'] if kind=='characters' else rec['gid'];assert db.execute('SELECT 1 FROM imprint WHERE owner=? AND event=?',(owner,rec['gid'])).fetchone();db.close()
    sheet=new.historical_sheet(d,path,rec['data']['equivalence_context'],True);assert any(r['identity']['gid']==rec['gid'] for r in sheet['equivalence_history'])
    c.event('ordered',[64]);d.event('ordered',[64]);assert structure(c)==structure(d);verify(d)
    ok('Bounded save/load, equivalence queues, original timestamps, reciprocal witnesses, character sheet and identical continuation')
assert hashlib.sha256(p.read_bytes()).hexdigest()==h
ok('Stage 18 source preserved')
print('LIMITS: Rooted path operands only (and explicit plane/index/compression aliases); no arbitrary expression or role equivalence. Single-position direct feedback substitutions seeded from existing automatic role work; further combinations use existing walker. Full oriented-state equality required; literal slots require identical recipe. Existing recognition and scheduling rules remain; full physical persistence tested only on bounded archive. Fresh archive required.',flush=True)
