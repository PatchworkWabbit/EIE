#!/usr/bin/env python3
"""Fix 5 regression; prior version needed only for baseline comparison."""
import hashlib,json,pathlib,tempfile
from collections import Counter
import eie_foundation_v0_6_stage19_fix4 as old
import eie_foundation_v0_6_stage20_fix5 as new

def build(m):
    e=m.Engine()
    for c in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable'):e.event(c,[])
    return e

def frontier(e):return e.ordered_units,e.ordered_turn,e.ordered_spine,e.ordered_stage,e.ordered_lane

def structure(e):return [new.structural_record(r) for r in e.records]
def ok(s):print('PASS',s,flush=True)

def verify(e):
    depth={};roles=Counter();returns={r['data'].get('recursive_expression'):r for r in e.archives['zero_returns'] if 'recursive_expression' in r['data']}
    visits=Counter(r['data']['expression_context'] for r in e.archives['expression_visits'])
    cycles=Counter(r['data']['expression_context'] for r in e.archives['expression_cycles'])
    actual_visits=actual_cycles=0
    for r in e.archives['recursive_expressions']:
        g=r['gid'];d=r['data'];a=e._existing(d['recursive_application'])['data'];ctx=e._existing(d['recursive_context']);p=d['path'];children=d['recursive_children']
        assert ctx['family']=='zn' and e._eq_path(g)==(p,[g])
        assert a['application_outputs']==[p] and e.shape_by_witness[d['relation_witness']]==(d['applied_role'],d['application_inputs'],[p])
        assert returns[g]['data']['source_record']==g and returns[g]['data']['returned_paths']==[p]
        assert returns[g]['data']['slot_record']==ctx['gid'] and ctx['gid']<g
        assert all(c<ctx['gid'] for c in children)
        assert g in e.address_source or g in e.shape_source_seen
        depth[g]=1+max((depth[c] for c in children),default=0)
        actual_visits+=visits[ctx['gid']];actual_cycles+=cycles[ctx['gid']]
        if children:
            red=e._existing(d['recursive_reduction']);rd=red['data'];ld=e._existing(d['recursive_link'])['data'];td=e._existing(d['recursive_parent_trial'])['data']
            assert red['family']=='nested_reuses' and rd['nested_after']==[p] and rd['nested_witness']==d['relation_witness']
            assert rd['nested_before']==td['shape_sources'] and rd['nested_trial']==d['recursive_parent_trial']
            assert all(c in rd['application_inputs'] for c in children)
            assert all(e._existing(c)['data']['recursive_application']==ld['shape_steps'][0] for c in children)
            assert ld['shape_steps'][1]==d['recursive_application']
            assert e._eq_match(d['applied_role'],rd['application_inputs'],d['relation_witness']) is not None
            assert ctx['data']['parent_zn']==e._existing(children[0])['data']['recursive_context']
            roles[e._existing(d['applied_role'])['data']['name']]+=1
        else:assert d['recursive_reduction'] is None
    for r in e.archives['expression_cycles']:
        d=r['data'];seq=[e._existing(q)['data']['local_turn'] for q in d['expression_visits']]
        assert seq==['','I','II','III','IIII']
    return {'nodes':len(depth),'completed':sum(n>1 for n in depth.values()),'max_depth':max(depth.values(),default=0),'recursive_visits':actual_visits,'recursive_cycles':actual_cycles,'roles':dict(roles),'pending':len(e.recursive_pending)}

p=pathlib.Path(old.__file__);h=hashlib.sha256(p.read_bytes()).hexdigest();a=build(old);b=build(new)
for tick in (256,512,768,1024):
    a.event('ordered',[256]);b.event('ordered',[256]);assert frontier(a)==frontier(b)
    assert a.states==b.states
    data=verify(b);print('AUTONOMOUS',json.dumps({'ticks':tick,'records':len(b.records),'paths':len(b.paths),'master_cycles':len(b.archives['cycles']),**data}),flush=True)
assert data['completed'] and data['max_depth']>=2
assert all(r['data']['command'] in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable','ordered') for r in b.archives['events'])
ok('Autonomous nested child associations with witnessed output; original primitive map and master frontier match Stage 19')
# A nested node is not an alias for a literal action segment.
n=next(r for r in b.archives['recursive_expressions'] if r['data']['recursive_children']);assert b._eq_proof(b.roles['slot_relation'],n['gid'],n['data']['path']) is None
ok('Literal action slot rejects recursive-expression output aliases')
assert new.replay(b.records).records==structure(b)
ok('Full autonomous archive deterministic structural replay and archive hash/clock validation')
# Print one deepest real ancestry, preserving the original witness IDs.
rows=b.archives['recursive_expressions'];depth={}
for r in rows:depth[r['gid']]=1+max((depth[c] for c in r['data']['recursive_children']),default=0)
node=max(rows,key=lambda r:depth[r['gid']]);chain=[]
while True:
    d=node['data'];chain.append({'expression':node['gid'],'context':d['recursive_context'],'role':b._existing(d['applied_role'])['data']['name'],'inputs':[b._existing(q)['data']['recipe'] for q in d['application_inputs']],'output':b._existing(d['path'])['data']['recipe'],'witness':d['relation_witness'],'reduction':d['recursive_reduction']})
    if not d['recursive_children']:break
    node=b._existing(d['recursive_children'][0])
print('DEEPEST',json.dumps(chain[::-1]),flush=True)
c=build(new);c.event('ordered',[128]);verify(c);before=dict(c.paths);f=frontier(c);c.event('catchup',[8]);assert before==c.paths and f==frontier(c);verify(c)
ok('Manual catch-up does not generate primitive paths or advance master')
with tempfile.TemporaryDirectory() as td:
    path=str(pathlib.Path(td)/'archive.json');new.save(c,path);d=new.load(path)
    assert c.records==d.records and c.recursive_pending==d.recursive_pending and c.recursive_nodes==d.recursive_nodes and c.expression_queue==d.expression_queue
    rec=next(r for r in c.archives['recursive_expressions'] if r['data']['recursive_children']);ctx=rec['data']['recursive_context']
    for kind in ('characters','discoveries'):
        db=new.witness_db(path,kind);row=db.execute('SELECT payload FROM witness WHERE gid=?',(rec['gid'],)).fetchone();assert json.loads(row[0])==rec
        owner=ctx if kind=='characters' else rec['gid'];assert db.execute('SELECT 1 FROM imprint WHERE owner=? AND event=?',(owner,rec['gid'])).fetchone();db.close()
    sheet=new.historical_sheet(d,path,ctx,True);assert any(r['identity']['gid']==rec['gid'] for r in sheet['recursive_history'])
    c.event('ordered',[64]);d.event('ordered',[64]);assert structure(c)==structure(d);verify(d)
    ok('Bounded save/load, pending recursive links, local exploration queue, character sheet, reciprocal timestamps and identical continuation')
assert hashlib.sha256(p.read_bytes()).hexdigest()==h
ok('Stage 19 source preserved')
print('LIMITS: exact witnessed producer-consumer links; one child substitution per existing consumer input position; existing rooted output only, no provisional child or general law. Reuses existing composition pass with one pending link per pass; selection follows existing observed-link order, not learned optimisation. Local contexts inherit existing expression queue. Full physical persistence tested on bounded archive. Fresh archive required.',flush=True)
