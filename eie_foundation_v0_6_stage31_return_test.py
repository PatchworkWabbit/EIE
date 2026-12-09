#!/usr/bin/env python3
"""Connection Fix 1: real returns, existing role references and witness sheets.
Run beside Stage 30 and Stage 31. No target expressions are requested.
"""
import ast
import hashlib
import json
import pathlib
import tempfile
from collections import Counter
import eie_foundation_v0_6_stage30_restoration as old
import eie_foundation_v0_6_stage31_return as new


def sha(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


def functions(module):
    return Counter((n.name, ast.dump(n, include_attributes=False))
                   for n in ast.walk(ast.parse(pathlib.Path(module.__file__).read_text()))
                   if isinstance(n, ast.FunctionDef))


def build(module, physical=False):
    e = module.Engine(replay=not physical)
    for command in ('zero-enable', 'zn-enable', 'role-enable', 'expression-enable', 'shape-enable'):
        e.event(command, [])
    return e


def metrics(e):
    return dict(paths=len(e.paths), records=len(e.records), cycles=len(e.archives['cycles']),
                roles=len(e.roles), returns=len(e.archives['zero_returns']),
                workspace_routes=len(e.archives['workspace_routes']),
                workspace_executions=len(e.archives['workspace_executions']))


def verify(e):
    linked = set()
    for row in e.archives['zero_returns']:
        g = row['gid']; d = row['data']; source = d['source_record']; slot = d['slot_record']
        binding = e._existing(d['binding_record'])
        assert binding['data']['slot_record'] == slot
        assert binding['data']['source_record'] == source
        assert d['master_identity'] == e.master_identity
        assert g in e.address_source and source in e.address_source
        assert (source, g) in e.walk_edges and (g, source) in e.walk_edges
        for anchor in (0, e.master_identity):
            if source != anchor:
                assert (source, anchor) in e.walk_edges and (anchor, source) in e.walk_edges
        peers = new.references(binding) | new.references(e._existing(source)) | new.references({'data': {k:v for k,v in d.items() if k not in ('master_identity','return_roles','source_record','binding_record','slot_record','returned_paths','mode')}}) | {source}
        # Check links against the roles that actually existed at return time.
        expected = [role for role in e.roles.values() if role < g and
                    (role in peers or e._existing(role)['data']['evidence'] == source)]
        assert d['return_roles'] == expected, (g, expected, d['return_roles'])
        for role in expected:
            assert role in e.address_source
            assert role in new.references(row)
            assert (role, g) in e.walk_edges and (g, role) in e.walk_edges
            if role != source:
                assert (role, source) in e.walk_edges and (source, role) in e.walk_edges
        linked.update(expected)
    print('PASS', len(e.archives['zero_returns']), 'existing return events with source, actual Z0, binding, and existing role links; no invented roles', flush=True)
    print('Return events with existing role references:', sum(bool(r['data']['return_roles']) for r in e.archives['zero_returns']), flush=True)
    print('Distinct roles linked to returns:', len(linked), '/', len(e.roles), flush=True)
    return linked


if __name__ == '__main__':
    original = sha(old.__file__)
    a,b = functions(old),functions(new)
    assert Counter(n for n,_ in (a-b).elements()) == {'_return_zero':1,'historical_sheet':1}
    assert Counter(n for n,_ in (b-a).elements()) == {'_return_zero':1,'historical_sheet':1,'master_sheet':1}
    print('PASS only original return and sheet display functions changed; master sheet extended; other function bodies unchanged', flush=True)
    base=build(old); e=build(new,True)
    base.event('ordered',[64]); e.event('ordered',[64])
    print('STAGE30',json.dumps(metrics(base)),flush=True)
    print('STAGE31',json.dumps(metrics(e)),flush=True)
    assert base.states == e.states
    assert (base.ordered_units,base.ordered_turn,base.ordered_spine,base.ordered_stage,base.ordered_lane)==(e.ordered_units,e.ordered_turn,e.ordered_spine,e.ordered_stage,e.ordered_lane)
    assert base.roles == e.roles
    assert metrics(base)==metrics(e)
    print('PASS matched 64-tick original frontier, registered roles and recorded activity counts',flush=True)
    linked=verify(e)
    assert linked==set(e.roles.values())
    assert new.replay(e.records).records==[new.structural_record(r) for r in e.records]
    print('PASS full deterministic archive replay',flush=True)
    # Actual physical persistence and both witness stores, with a bounded run.
    s=build(new,True);s.event('ordered',[16]);verify(s)
    with tempfile.TemporaryDirectory() as td:
        path=str(pathlib.Path(td)/'archive.json');new.save(s,path); t=new.load(path)
        assert s.records==t.records;root=s.master_identity
        ch=new.witness_db(path,'characters');di=new.witness_db(path,'discoveries')
        try:
            for r in s.archives['zero_returns']:
                g=r['gid']; d=r['data']; slot=d['slot_record']
                for owner in (root,slot):
                    row=ch.execute('SELECT snapshot FROM imprint WHERE owner=? AND event=? AND peer=?',(owner,g,g)).fetchone()
                    assert row and json.loads(row[0])==new.stamped_id(r)
                for peer in {root,slot,d['binding_record'],d['source_record'],*d['return_roles']}:
                    row=di.execute('SELECT snapshot FROM imprint WHERE owner=? AND event=? AND peer=?',(g,g,peer)).fetchone()
                    assert row and json.loads(row[0])==new.stamped_id(s._existing(peer))
                    row=ch.execute('SELECT snapshot FROM imprint WHERE owner=? AND event=? AND peer=?',(peer,g,g)).fetchone()
                    assert row and json.loads(row[0])==new.stamped_id(r)
            for db in (ch,di):
                assert db.execute('SELECT COUNT(*) FROM witness').fetchone()[0]==len(s.records)
                for g,payload in db.execute('SELECT gid,payload FROM witness'):
                    assert json.loads(payload)==s._existing(g)
            print('PASS',len(s.archives['zero_returns']),'physical reciprocal return imprints and all',len(s.records),'records in both witness databases',flush=True)
        finally:
            ch.close();di.close()
        master=new.historical_sheet(s,path,root,True)
        assert [x['record'] for x in master['received_return_history']]==[r['data'] for r in s.archives['zero_returns']]
        slot=next(r['data']['slot_record'] for r in s.archives['zero_returns'] if r['data']['slot_record']!=root)
        sheet=new.historical_sheet(s,path,slot,True)
        assert [x['record'] for x in sheet['received_return_history']]==[r['data'] for r in s.archives['zero_returns'] if r['data']['slot_record']==slot]
        assert len(new.master_sheet(s)['registered_roles'])==len(s.roles)
        print('PASS existing master and ZN sheet views expose actual return histories',flush=True)
        s.event('ordered',[4]);t.event('ordered',[4]);assert [new.structural_record(r) for r in s.records]==[new.structural_record(r) for r in t.records]
        new.save(s,path);assert new.load(path).records==s.records
        print('PASS bounded physical save, load and continuation',flush=True)
    # Distinguish recorded discovery from explicit return. No blanket claim.
    direct={r['data']['source_record'] for r in e.archives['zero_returns']}
    print('Direct source returns by family:',json.dumps(dict(Counter(e._existing(g)['family'] for g in direct)),sort_keys=True),flush=True)
    print('Paths directly returned:',len(direct.intersection(e.paths.values())),'/',len(e.paths),flush=True)
    print('Roles directly returned as source:',len(direct.intersection(e.roles.values())),'/',len(e.roles),flush=True)
    assert sha(old.__file__)==original
    print('PASS Stage 30 unchanged',original,flush=True)
    print('LIMITS: Every emitted *0 return linked; this does not prove every newly discovered record independently invokes *0. Role links reference existing registered roles, not new mathematical rules. Fix 2 onward outstanding. Existing ray observer and workspace addressing unchanged. Physical persistence bounded; use a new archive.',flush=True)
