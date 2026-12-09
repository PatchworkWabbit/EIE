#!/usr/bin/env python3
"""Regression of character navigation, archived route roles and archive continuity."""
import hashlib,tempfile
from pathlib import Path
import eie_foundation_v0_6_stage34_character_search as old
import eie_foundation_v0_6_stage35_character_links as new
COMMANDS=('zero-enable','zn-enable','role-enable','expression-enable','shape-enable','return-coverage','knowledge-connect','knowledge-reuse','resource-availability','slot-availability')
def init(m,structural=False):
    e=m.Engine(replay=structural)
    for cmd in COMMANDS:e.event(cmd,[])
    return e
def audit(e):
    expected={};local={}
    for row in e.archives['zero_returns']:
        gid=row['gid'];source=row['data']['source_record'];expected.setdefault(source,[]).append(gid)
        for owner in e._resource_owners(gid):
            if owner!=e.master_identity:local.setdefault(owner,{}).setdefault(source,[]).append(gid)
            if owner!=source:assert (owner,source) in e.walk_edges and (source,owner) in e.walk_edges
    assert expected==e.sheet_master_returns and local==e.sheet_local_returns
    for owner,resources in local.items():
        if not e.replaying:
            result=e.recall_character(owner)
            assert result['address']==owner and result['record'] is e._existing(owner)
            assert resources==result['direct_resources']
        for source in list(resources)[:1]:assert e.recall_resource(owner,source)['record'] is e._existing(source)
    comparisons=e.archives['route_comparisons']
    for row in comparisons:
        q=row['gid'];role=e.roles['exploration:route:#'+str(q)];d=row['data']
        assert e._existing(role)['data']['evidence']==q
        assert role in expected and (role,q) in e.walk_edges
        assert (role,d['route_long']) in e.walk_edges and (role,d['route_short']) in e.walk_edges
    starts=[r for r in e.archives['pattern_contexts'] if r['data']['kind'].startswith('existing expression explorer')]
    ids={r['gid'] for r in starts}
    reuses=[r for r in e.archives['route_reuses'] if r['data']['route_original_context'] in ids]
    for r in reuses:
        d=r['data'];assert e._existing(d['route_long'])['data']['state']==e._existing(d['route_short'])['data']['state']
        assert {d['route_from'],d['route_to']}=={d['route_long'],d['route_short']}
        assert e._existing(d['route_original_context'])['data']['pattern_anchor']==d['route_from']
        assert e._existing(d['route_context'])['data']['pattern_anchor']==d['route_to']
        assert e._existing(d['route_binding'])['data']['source_record']==d['route_role']
    print('Returned resources:',len(expected),'addressable local sheets:',len(local),'learned route roles:',len(comparisons),'ordinary explorer starts:',len(starts),'route reuses from ordinary starts:',len(reuses),flush=True)
    return starts,reuses
def main():
    original=hashlib.sha256(Path(old.__file__).read_bytes()).hexdigest()
    with tempfile.TemporaryDirectory() as td:
        p=str(Path(td)/'archive.json');a=init(old);a.event('ordered',[8]);old.save(a,p)
        b=new.load(p);assert a.records==b.records
        prefix=list(b.records);b.event('character-links',[]);assert b.records[:len(prefix)]==prefix
        print('PASS exact historical prefix:',len(prefix),'records',flush=True)
        b.event('ordered',[16]);audit(b)
        new.save(b,p);c=new.load(p)
        assert c.records==b.records and c.walk_edges==b.walk_edges and c.sheet_local_returns==b.sheet_local_returns and list(c.expression_queue)==list(b.expression_queue)
        print('PASS same-file physical replay and reconstruction:',len(c.records),'stamped records',flush=True)
    b=init(new,True);b.event('character-links',[])
    for _ in range(8):b.event('ordered',[8])
    starts,reuses=audit(b)
    print('Structural ordinary run: 64 ticks;',len(b.records),'records;',len(b.paths),'paths;',len(b.archives['cycles']),'master cycles',flush=True)
    assert starts and b.archives['route_comparisons'] and reuses
    alt_slots={r['data']['pattern_context'] for r in reuses}
    visits=[r for r in b.archives['expression_visits'] if r['data']['expression_context'] in alt_slots]
    print('Alternate contexts from ordinary starts:',len(alt_slots),'; actual local orientation visits in those contexts:',len(visits),flush=True)
    print('Route direction examples:',[(b._existing(r['data']['route_from'])['data']['recipe'],b._existing(r['data']['route_to'])['data']['recipe']) for r in reuses[:5]],flush=True)
    print('Route reuse from ordinary contexts:',[(r['gid'],r['data']['route_original_context'],r['data']['route_context']) for r in reuses[:5]],flush=True)
    assert hashlib.sha256(Path(old.__file__).read_bytes()).hexdigest()==original
    print('PASS original source unchanged',flush=True)
    print('LIMIT: existing learned rooted alternatives are offered to the inherited queue, not an independently derived full search scheduler. No assertion of arbitrary operational execution or general optimisation.',flush=True)
if __name__=='__main__':main()
