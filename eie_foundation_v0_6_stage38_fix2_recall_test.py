#!/usr/bin/env python3
"""Fix 2: character component recall and same-archive regression."""
import hashlib,tempfile
from pathlib import Path
import eie_foundation_v0_6_stage37_fix1_expansion as old
import eie_foundation_v0_6_stage38_fix2_recall as new
COMMANDS=('zero-enable','zn-enable','role-enable','expression-enable','shape-enable','return-coverage','knowledge-connect','knowledge-reuse','resource-availability','slot-availability','character-links','immediate-sheet-expansion')
def init(cls,structural=False):
    e=cls(replay=structural)
    for cmd in COMMANDS:e.event(cmd,[])
    return e

def project(e):return [(r['family'],r['key'],r['data']) for r in e.records]

class Observed(new.Engine):
    def __init__(self,*args,**kwargs):
        self.recalled_edges=[];super().__init__(*args,**kwargs)
    def recall_resource(self,owner,source):
        result=super().recall_resource(owner,source)
        if result['relationship_witness'] is not None:
            self.recalled_edges.append((owner,source,result['relationship_witness']))
        return result

def main():
    original=hashlib.sha256(Path(old.__file__).read_bytes()).hexdigest()
    with tempfile.TemporaryDirectory() as td:
        p=str(Path(td)/'archive.json');a=init(old.Engine);a.event('ordered',[12]);old.save(a,p)
        b=new.load(p);assert b.records==a.records
        print('PASS exact Stage 37 archive:',len(b.records),'stamped records',flush=True)
        legacy_missing=0;edges=0;unreturned=0;families=set()
        for owner in {q for q,s in b.walk_edges if q}:
            sheet=b.recall_character(owner);parts=b._character_parts(owner)
            assert sheet['reciprocal_links']==parts and set(parts)<=set(sheet['direct_resources'])
            legacy=a.recall_character(owner)['direct_resources'];legacy_missing+=len(set(parts)-set(legacy))
            for source,witness in parts.items():
                result=b.recall_resource(owner,source)
                assert result['record'] is b._existing(source) and result['relationship_witness']==witness and result['direct_resource']
                assert b._existing(witness)['gid']==witness and b.walk_edges[source,owner]==witness
                if not result['master_returns']:unreturned+=1
                edges+=1;families.add(result['record']['family'])
        assert legacy_missing>0 and edges>0
        print('PASS reciprocal component recall:',edges,'directional links;',legacy_missing,'formerly absent from direct resource display;',len(families),'families;',unreturned,'links without a master return',flush=True)
        q=new.search_characters(b,'family=paths');by_owner={c['gid']:c['matching_direct_resources'] for c in q['characters']}
        assert q['matching_resources'];pairs=0
        for source in q['matching_resources']:
            for owner in b._character_parts(source):
                assert source in by_owner[owner];pairs+=1
        print('PASS attribute search reciprocal character hits:',pairs,flush=True)
        b.event('ordered',[4]);new.save(b,p);c=new.load(p)
        assert b.records==c.records and b.walk_edges==c.walk_edges and b.sheet_master_returns==c.sheet_master_returns and b.sheet_local_returns==c.sheet_local_returns
        print('PASS same-file physical replay:',len(c.records),'records',flush=True)
        b.event('ordered',[4]);c.event('ordered',[4]);assert project(b)==project(c)
        print('PASS deterministic continuation',flush=True)
    a=init(old.Engine,True);b=init(Observed,True)
    for _ in range(4):
        a.event('ordered',[8]);b.event('ordered',[8]);assert a.records==b.records and a.walk_edges==b.walk_edges and a.states==b.states
    traversed=[r for r in b.archives['shape_trials'] if r['data'].get('walk_from') and r['data'].get('walk_to') and r['data'].get('walk_witness')]
    assert traversed and b.recalled_edges
    recalled=set(b.recalled_edges)
    assert all((r['data']['walk_from'],r['data']['walk_to'],r['data']['walk_witness']) in recalled for r in traversed)
    print('PASS autonomous splitter traversal recalled original witnessed components:',len(traversed),'recorded trials;',len(b.recalled_edges),'recall calls on witnessed edges',flush=True)
    print('PASS identical matched 32-tick records and master state:',len(b.records),'records;',len(b.paths),'paths;',len(b.archives['cycles']),'cycles',flush=True)
    assert hashlib.sha256(Path(old.__file__).read_bytes()).hexdigest()==original
    print('PASS Stage 37 unchanged:',original,flush=True)
    print('LIMIT: no new execution or merger semantics; no claim that every resource was executed or that every future relationship is independently discovered. No new archive events.',flush=True)
if __name__=='__main__':main()
