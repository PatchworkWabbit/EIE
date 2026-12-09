#!/usr/bin/env python3
"""Regression for Fix 1: same archive, real returns, reciprocal recovery."""
import hashlib, json, pathlib, tempfile
import eie_foundation_v0_6_stage31_return as old
import eie_foundation_v0_6_stage31_return_continuity as new

def build(m,ticks=8):
    e=m.Engine()
    for c in ('zero-enable','zn-enable','role-enable','expression-enable','shape-enable'):e.event(c,[])
    e.event('ordered',[ticks]);return e

def frontier(e):
    return (e.ordered_units,e.ordered_turn,e.ordered_spine,e.ordered_stage,e.ordered_lane,len(e.archives['cycles']))

def coverage(e):
    returned={r['data']['source_record'] for r in e.archives['zero_returns']}
    eligible={r['gid'] for r in e.records if r['family']!='events' and not e._coverage_bookkeeping(r)}
    assert eligible<=returned, sorted(eligible-returned)[:20]
    for g in eligible:
        assert g in e.address_source
        if g!=e.master_identity:assert (e.master_identity,g) in e.walk_edges
    assert set(e.paths.values())<=returned and set(e.roles.values())<=returned
    for r in e.archives['zero_returns']:
        d=r['data'];g=r['gid'];s=d['source_record'];b=e._existing(d['binding_record'])
        assert d['master_identity']==e.master_identity and b['data']['source_record']==s
        assert (s,g) in e.walk_edges and (g,s) in e.walk_edges
        if d.get('return_coverage'):
            assert d['return_participants']==sorted(q for q in new.references(e._existing(s))|{s} if 0<q<=s)
            assert d['returned_paths']==([s] if e._existing(s)['family']=='paths' else [])
            assert b['data']['operation_registration']
            assert e.keys[('zero_releases',str(b['gid']))]>g
    print('PASS direct returns:',len(eligible),'/',len(eligible),'eligible records;',len(e.paths),'paths;',len(e.roles),'roles',flush=True)

def sheets(e,path):
    ch=new.witness_db(path,'characters');di=new.witness_db(path,'discoveries');count=0
    try:
        for r in e.archives['zero_returns']:
            g=r['gid'];d=r['data'];s=d['source_record']
            peers={e.master_identity,d['slot_record'],s,*d['return_roles']}|{q for q in new.references(e._existing(s)) if 0<q<g}
            for q in peers:
                if q>=g:continue
                a=ch.execute('SELECT snapshot FROM imprint WHERE owner=? AND event=? AND peer=?',(q,g,g)).fetchone()
                b=di.execute('SELECT snapshot FROM imprint WHERE owner=? AND event=? AND peer=?',(g,g,q)).fetchone()
                assert a and json.loads(a[0])==new.stamped_id(r),(g,q,'character')
                assert b and json.loads(b[0])==new.stamped_id(e._existing(q)),(g,q,'discovery')
                count+=1
        for db in (ch,di):
            assert db.execute('SELECT COUNT(*) FROM witness').fetchone()[0]==len(e.records)
            for g,payload in db.execute('SELECT gid,payload FROM witness'):assert json.loads(payload)==e._existing(g)
    finally:ch.close();di.close()
    print('PASS',count,'reciprocal return/participant pairs;',len(e.records),'complete stamped records in both stores',flush=True)

if __name__=='__main__':
    original=hashlib.sha256(pathlib.Path(old.__file__).read_bytes()).hexdigest()
    assert new.VERSION==old.VERSION and new.ARCHIVE==old.ARCHIVE
    with tempfile.TemporaryDirectory() as td:
        path=str(pathlib.Path(td)/'existing-stage31.json');e=build(old);old.save(e,path)
        prefix=e.records[:];t=new.load(path);assert t.records==prefix and not t.return_coverage_enabled
        print('PASS original Stage 31 opened unchanged:',len(prefix),'records; same archive format and filename',flush=True)
        t.event('return-coverage',[]);assert t.records[:len(prefix)]==prefix
        assert frontier(t)==frontier(e) and t.roles==e.roles and t.paths==e.paths and t.zero_active==e.zero_active
        coverage(t);print('PASS no new role, path or master advancement during return coverage',flush=True)
        new.save(t,path);u=new.load(path);assert u.records==t.records and u.return_coverage_enabled
        assert json.loads(pathlib.Path(path+'.bak').read_text())['records']==prefix
        sheets(u,path);n=len(u.records)
        u.event('ordered',[4]);t.event('ordered',[4]);assert list(map(new.structural_record,u.records))==list(map(new.structural_record,t.records))
        assert u.records[:len(prefix)]==prefix
        coverage(u);new.save(u,path);v=new.load(path);assert v.records==u.records;sheets(v,path)
        print('PASS same-file save/load and deterministic continuation:',n,'->',len(v.records),'records',flush=True)
        # Delete only the primary JSON; recover a missing record or entire archive from actual witnesses.
        pathlib.Path(path).unlink();q=new.repair_work(path,budget=4096)
        while not q['exact_archive_verified'] and any(x['status']=='pending' for x in q['errors']):q=new.repair_work(path,budget=4096)
        assert q['exact_archive_verified'],q.get('verification_error')
        recovered=str(pathlib.Path(td)/'recovered.json');restored=new.repair_export(path,recovered)
        w=new.load(recovered);assert w.records==v.records and w.return_coverage_enabled and len(restored)==len(v.records)
        print('PASS complete primary archive loss: recovered',len(restored),'/',len(v.records),'exact original records, hashes and timestamps',flush=True)
        w.event('ordered',[1]);v.event('ordered',[1]);assert list(map(new.structural_record,w.records))==list(map(new.structural_record,v.records));coverage(w)
        print('PASS deterministic continuation after recovery',flush=True)
    b=build(new,2);b.event('zero-bind',[b.master_identity,b.paths['']]);bound=b.zero_active.copy();b.event('return-coverage',[]);assert b.zero_active==bound;coverage(b)
    print('PASS existing active master association preserved',flush=True)
    assert hashlib.sha256(pathlib.Path(old.__file__).read_bytes()).hexdigest()==original
    print('PASS original Stage 31 source unchanged',original,flush=True)
    print('LIMITS: Stage 31 same-file continuation verified, earlier schemas not verified. Coverage excludes command records and its own bookkeeping; returned records are not thereby mathematical proofs. Administrative coverage adds storage and work. Universal operational reuse is Fix 2 onward.',flush=True)
