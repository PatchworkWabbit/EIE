#!/usr/bin/env python3
"""Fix 2: same-archive, existing reciprocal walker connectivity regression."""
import hashlib, io, pathlib, tempfile, contextlib
import eie_foundation_v0_6_stage31_return_continuity as old
import eie_foundation_v0_6_stage32_knowledge as new
from eie_foundation_v0_6_stage31_return_continuity_test import build, frontier, coverage, sheets

def required(e):
    pairs=set()
    for r in e.archives['zero_returns']:
        source=e._existing(r['data']['source_record'])
        for record in (source,r):
            owner=record['gid']
            for peer in new.references(record):
                if not 0<peer<owner:continue
                p=e._existing(peer)
                if p['family']=='events' or e._coverage_bookkeeping(p):continue
                pairs.add((owner,peer))
    return pairs

def verify(e):
    pairs=required(e)
    assert all((a,b) in e.walk_edges and (b,a) in e.walk_edges for a,b in pairs)
    assert all(a in e.address_source and b in e.address_source for a,b in pairs)
    for a,b in pairs:assert e.walk_edges[a,b]==e.walk_edges[b,a]
    index=new.ArchiveIndex(e)
    assert all(b in index.refs[a] and a in index.reverse[b] for a,b in pairs)
    print('PASS',len(pairs),'explicit return/source relationships available in existing search index and reciprocal exploration map',flush=True)
    return pairs

if __name__=='__main__':
    original=hashlib.sha256(pathlib.Path(old.__file__).read_bytes()).hexdigest()
    assert new.VERSION==old.VERSION and new.ARCHIVE==old.ARCHIVE
    with tempfile.TemporaryDirectory() as td:
        path=str(pathlib.Path(td)/'existing.json')
        e=build(old,8);e.event('return-coverage',[]);old.save(e,path)
        before=e.records[:];t=new.load(path);assert t.records==before
        assert not t.knowledge_connection_enabled
        missing={(a,b) for a,b in required(t) if (a,b) not in t.walk_edges}
        original_edges=t.walk_edges.copy()
        print('Before activation:',len(before),'records;',len(missing),'missing explicit relationships;',len(original_edges),'directed map edges',flush=True)
        assert missing
        t.event('knowledge-connect',[])
        assert t.records[:-1]==before and t.records[-1]['data']['command']=='knowledge-connect'
        assert t.roles==e.roles and t.paths==e.paths and frontier(t)==frontier(e) and t.zero_active==e.zero_active
        assert all(t.walk_edges[k]==v for k,v in original_edges.items())
        verify(t);coverage(t)
        print('PASS all prior records, identities, timestamps, map edges, roles and paths unchanged; only activation record appended',flush=True)
        a,b=next(iter(sorted(missing)))
        output=io.StringIO()
        with contextlib.redirect_stdout(output):new.debug_lookup(t,['links',str(a)])
        assert f'#{b} | witness #' in output.getvalue()
        print('PASS existing debug links exposes restored walker relationship',a,b,flush=True)
        new.save(t,path);u=new.load(path);assert t.records==u.records and t.walk_edges==u.walk_edges and u.knowledge_connection_enabled
        print('PASS same-file save/replay, identical map',len(u.walk_edges),'directed edges',flush=True)
        prior=len(u.records);u.event('ordered',[4]);t.event('ordered',[4]);e.event('ordered',[4])
        assert list(map(new.structural_record,u.records))==list(map(new.structural_record,t.records))
        assert u.walk_edges==t.walk_edges
        assert frontier(u)==frontier(e) and u.paths.keys()==e.paths.keys()
        verify(u);coverage(u)
        print('PASS autonomous continuation:',prior,'->',len(u.records),'records;',len(u.paths),'paths; original master frontier matches baseline',flush=True)
        print('Existing pattern observation records:',len(u.archives['traversals']),'; core observations:',len(u.archives['core_observations']),'; shape applications:',len(u.archives['shape_applications']),flush=True)
        print('Exact-witness index entries:',len(u.shape_by_witness),'; unscanned records:',len(u.records)-u.shape_record_cursor,flush=True)
        new.save(u,path);v=new.load(path);assert v.records==u.records and v.walk_edges==u.walk_edges;sheets(v,path)
        print('PASS continued archive replay and existing reciprocal character sheets',flush=True)
    assert hashlib.sha256(pathlib.Path(old.__file__).read_bytes()).hexdigest()==original
    print('PASS previous source unchanged',original,flush=True)
    print('LIMITS: Fix 2 reconnects typed references, not all record types to executable roles. Existing recognition and reuse consumers continue under their original restrictions. Bounded tests; no physical loss/recovery retest. No new mathematical rule, selector or scheduler.',flush=True)
    # Separate bounded probe: actual autonomous use, not merely map membership.
    x=build(new,8);x.event('return-coverage',[])
    missing={frozenset((a,b)) for a,b in required(x) if (a,b) not in x.walk_edges}
    x.event('knowledge-connect',[]);n=len(x.records);x.event('ordered',[8])
    trials=[r for r in x.archives['shape_trials'] if r['gid']>n and 'walk_witness' in r['data']]
    used=[r for r in trials if frozenset((r['data']['walk_from'],r['data']['walk_to'])) in missing]
    print('8 additional ordinary ticks:',len(trials),'witnessed walker trials;',len(used),'used repaired pre-activation relationship pairs',flush=True)
