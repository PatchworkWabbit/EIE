#!/usr/bin/env python3
"""Matched autonomous exploration, typed witness validation, replay and persistence."""
import hashlib,json,pathlib,tempfile
from collections import Counter
import eie_foundation_v0_6_stage24_fix9_self as old
import eie_foundation_v0_6_stage25_fix9_core as new

def build(m,replay=False,observer=True):
    e=m.Engine(replay=replay)
    if not observer:e._observe_rays=lambda:None
    for c in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable'):e.event(c,[])
    return e

def frontier(e):return (e.ordered_units,e.ordered_turn,e.ordered_spine,e.ordered_stage,e.ordered_lane)
def structural(e):return [new.structural_record(r) for r in e.records]
def ok(s):print('PASS',s,flush=True)
def apps(e):return [r for r in e.archives['shape_applications'] if r['data']['relation_witness'] in e.core_witnesses]
def kind(e,r):return e._existing(e._existing(r['data']['relation_witness'])['data']['core_occurrence'])['data']['kind']
def measures(e):return {'records':len(e.records),'paths':len(e.paths),'cycles':len(e.archives['cycles']),**{k:v for k,v in new.backlog_status(e).items() if k.startswith('core_')},'observations':len(e.archives['core_observations']),'structure_roles':sum(n.startswith('self:structure:') for n in e.roles),'applications_by_kind':dict(Counter(kind(e,r) for r in apps(e))),'lifecycle_patterns':sum(r['data']['kind']=='association-return-release' for r in e.archives['core_patterns']),'lifecycle_witnesses':sum(e._existing(r['data']['core_occurrence'])['data']['kind']=='association-return-release' for r in e.archives['core_witnesses']),'relations':dict(Counter(r['data']['kind'] for r in e.archives['relations']))}

def alias_sig(e,d):
    ids=[]
    def token(q):
        if q is None:return None
        if q not in ids:ids.append(q)
        return [e._existing(q)['family'],ids.index(q)]
    return [d['kind'],token(d['core_context']),[token(q) for q in d['core_inputs']],[token(q) for q in d['core_outputs']],token(d['core_proof'])]

p=pathlib.Path(old.__file__);before=hashlib.sha256(p.read_bytes()).hexdigest()
a=build(old,True);b=build(new)
for e in (a,b):e.event('ordered',[128])
assert frontier(a)==frontier(b) and a.states==b.states
assert [r['data']['expanded_recipe'] for r in a.archives['cycles']]==[r['data']['expanded_recipe'] for r in b.archives['cycles']]
assert all(r['data']['command'] in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable','ordered') for r in b.archives['events'])
ok('Matched 128 ordinary ticks, identical master states and cycle recipes, no manual targets')
for r in b.archives['core_observations']:
    d=r['data'];assert alias_sig(b,d)==d['signature']
    assert all(g<r['gid'] for g in d['core_events'])
    if d['kind']=='association-return-release':
        binding,ret,release=map(b._existing,d['core_events']);s=d['core_inputs'][0]
        assert [x['family'] for x in (binding,ret,release)]==['zero_bindings','zero_returns','zero_releases']
        assert binding['data']['source_record']==ret['data']['source_record']==s==d['core_outputs'][0]
        assert binding['data']['slot_record']==ret['data']['slot_record']==release['data']['slot_record']==d['core_context']
        assert ret['data']['binding_record']==release['data']['binding_record']==binding['gid']
        assert not binding['data'].get('operation_registration') and not ret['data'].get('operation_registration')
    else:
        original,trace=map(b._existing,d['core_events']);td=trace['data']
        assert trace['family']=='traversals' and original['gid']==td['traversal_event']
        assert (d['kind'],d['core_context'],d['core_inputs'],d['core_outputs'],d['core_proof'])==(td['kind'],td['traversal_context'],td['traversal_inputs'],td['traversal_outputs'],td['traversal_witness'])
returns={r['data']['source_record']:r for r in b.archives['zero_returns'] if r['data'].get('core_role') is not None}
for r in b.archives['core_patterns']:
    d=r['data'];x,y=(b._existing(d[k])['data'] for k in ('core_first','core_repeat'))
    assert x['signature']==y['signature']==d['signature']
    assert (x['core_context'],x['core_inputs'],x['core_outputs'])!=(y['core_context'],y['core_inputs'],y['core_outputs'])
    role=b.core_registered[r['gid']];assert b._existing(role)['data']['evidence']==r['gid']
    ret=returns[r['gid']];assert ret['data']['slot_record']==b.master_identity and ret['data']['core_role']==role
    assert r['gid'] in b.address_source and role in b.address_source and d['core_function'] in b.address_source
    assert b._existing(d['core_function'])['data']['version']==new.VERSION
ok('Original typed signatures, distinct associations, Z0 returns, roles and versioned core descriptions verified')
for r in b.archives['core_witnesses']:
    d=r['data'];o=b._existing(d['core_occurrence'])['data'];patt=b._existing(d['core_pattern'])['data']
    assert (d['core_inputs'],d['core_outputs'])==(o['core_inputs'],o['core_outputs']) and o['signature']==patt['signature']
    assert b.shape_by_witness[r['gid']]==(d['core_role'],d['core_inputs'],d['core_outputs'])
    assert all(q in b.address_source for q in [r['gid'],*d['core_inputs'],*d['core_outputs']])
    assert b._eq_match(d['core_role'],[b.paths['']]*len(d['core_inputs']),r['gid']) is None
assert any(r['data']['core_occurrence'] not in (b._existing(r['data']['core_pattern'])['data']['core_first'],b._existing(r['data']['core_pattern'])['data']['core_repeat']) for r in b.archives['core_witnesses'])
ok('Later distinct typed instances indexed; unsupported equivalences rejected')
for r in apps(b):
    d=r['data'];assert (d['applied_role'],d['application_inputs'],d['application_outputs'])==b.core_witnesses[d['relation_witness']]
    assert d['relation_witness']<r['gid'] and b._existing(d['shape_application'])['family']=='shape_trials'
    for q in d['application_outputs']:
        ret=next(x for x in b.archives['zero_returns'] if x['data']['slot_record']==d['output_context'] and x['data']['source_record']==q)
        assert ret['data']['returned_paths']==([q] if b._existing(q)['family']=='paths' else [])
ex=next(r for r in apps(b) if kind(b,r)=='association-return-release');d=ex['data'];w=b._existing(d['relation_witness']);obs=b._existing(w['data']['core_occurrence'])['data'];source=obs['core_inputs'][0]
assert d['application_inputs']==d['application_outputs']==[source] and d['output_context']!=obs['core_context'] and b._existing(source)['family']!='paths'
print('EXAMPLE',json.dumps({'application':ex['gid'],'pattern':w['data']['core_pattern'],'witness':w['gid'],'source':source,'source_family':b._existing(source)['family'],'original_context':obs['core_context'],'original_events':obs['core_events'],'recall_context':d['output_context']}),flush=True)
ok('Autonomous non-path recall into separate ZN through earned expression slots')
print('UPGRADE',json.dumps(measures(b)),flush=True)
assert new.replay(b.records).records==structural(b)
ok('Full deterministic replay of stamped autonomous archive')
c=build(new,True,False);c.event('ordered',[128]);assert c.states==b.states and frontier(c)==frontier(b)
assert c.archives['core_patterns'] and c.core_witnesses
assert not any(r['data']['kind'] in ('addition','repeat','group','difference') for r in c.archives['relations'])
print('OBSERVER_DISABLED',json.dumps(measures(c)),flush=True)
ok('Core learning survives observer removal; observer still required for ray mathematical recognition')
s=build(new);s.event('ordered',[48]);f=frontier(s);paths=dict(s.paths);s.event('catchup',[2]);assert f==frontier(s) and paths==s.paths
ok('Manual catch-up preserves frontier and paths')
with tempfile.TemporaryDirectory() as td:
    path=str(pathlib.Path(td)/'archive.json');new.save(s,path);t=new.load(path);assert t.records==s.records
    r=s.archives['core_patterns'][0];g=r['gid']
    for k in ('characters','discoveries'):
        db=new.witness_db(path,k);row=db.execute('SELECT payload FROM witness WHERE gid=?',(g,)).fetchone();assert json.loads(row[0])==r
        owner=s.master_identity if k=='characters' else g
        assert db.execute('SELECT 1 FROM imprint WHERE owner=? AND event=?',(owner,g)).fetchone();db.close()
    sheet=new.historical_sheet(t,path,t.master_identity,True);assert any(x['identity']['gid']==g for x in sheet['core_history'])
    s.event('ordered',[8]);t.event('ordered',[8]);assert structural(s)==structural(t)
    ok('Bounded physical save/load, original stamps, master history, reciprocal imprints and continuation')
assert hashlib.sha256(p.read_bytes()).hexdigest()==before
ok('Stage 24 unchanged')
print('LIMITS: Supplied typed alias recognition and trace adapters, not learned source code. Roles match across IDs of the same types. Initial two instances seed expression work; later distinct exact instances are indexed. Exact recall returns an existing record without re-executing its original host function. Empty outputs and role-valued operands are evidence only. No source rewriting or observer replacement. Fresh archive required; bounded persistence.',flush=True)
