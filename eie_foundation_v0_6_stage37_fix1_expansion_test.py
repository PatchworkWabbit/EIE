#!/usr/bin/env python3
"""Fix 1: verify publication at emit time, and same-file continuity."""
import hashlib,tempfile
from pathlib import Path
import eie_foundation_v0_6_stage35_character_links as old
import eie_foundation_v0_6_stage37_fix1_expansion as new
COMMANDS=('zero-enable','zn-enable','role-enable','expression-enable','shape-enable','return-coverage','knowledge-connect','knowledge-reuse','resource-availability','slot-availability','character-links')
def init(cls,structural=False):
    e=cls(replay=structural)
    for cmd in COMMANDS:e.event(cmd,[])
    return e

def audit(e):
    eligible=[r for r in e.records if r['family']!='events' and not e._coverage_bookkeeping(r)]
    for row in eligible:
        g=row['gid'];assert g in e.sheet_master_returns and e.address_source[g]==g
        assert (0,g) in e.walk_edges
        for owner in e._discovery_owners(row):
            if owner==e.master_identity:continue
            assert g in e.sheet_local_returns[owner]
            if owner!=g:assert (owner,g) in e.walk_edges and (g,owner) in e.walk_edges
        assert e.recall_resource(e.master_identity,g)['record'] is row
    for source,returns in e.sheet_master_returns.items():
        for ret in returns:
            assert e._existing(ret)['family']=='zero_returns'
            assert e._existing(ret)['data']['source_record']==source
    return len(eligible)

class ObservedEngine(new.Engine):
    def __init__(self,*args,**kwargs):
        self.observed=[];super().__init__(*args,**kwargs)
    def emit(self,family,key,data):
        exists=(family,key) in self.keys;g=super().emit(family,key,data)
        if getattr(self,'immediate_sheet_expansion',False) and not exists:
            row=self._existing(g)
            if family!='events' and not self._coverage_bookkeeping(row):
                assert self.records[-1]['gid']==g and g in self.sheet_master_returns
                assert self.address_source[g]==g and self.recall_resource(self.master_identity,g)['record'] is row
                assert (self.master_identity,g) in self.walk_edges or g==self.master_identity
                for owner in self._discovery_owners(row):
                    if owner!=self.master_identity:assert g in self.sheet_local_returns[owner]
                self.observed.append((g,family,len(self.sheet_master_returns[g])))
        return g

def main():
    original=hashlib.sha256(Path(old.__file__).read_bytes()).hexdigest()
    with tempfile.TemporaryDirectory() as td:
        p=str(Path(td)/'archive.json');a=init(old.Engine);a.event('ordered',[8]);old.save(a,p)
        b=new.load(p);assert a.records==b.records
        prefix=list(b.records);b.event('immediate-sheet-expansion',[]);assert b.records[:len(prefix)]==prefix
        print('PASS exact Stage 35 historical prefix:',len(prefix),'stamped records',flush=True)
        b.event('ordered',[8]);n=audit(b);new.save(b,p);c=new.load(p)
        assert b.records==c.records and b.sheet_master_returns==c.sheet_master_returns and b.sheet_local_returns==c.sheet_local_returns and b.walk_edges==c.walk_edges
        print('PASS same-file save, replay and reconstruction:',len(c.records),'records;',n,'eligible discoveries',flush=True)
        b.event('ordered',[4]);c.event('ordered',[4]);project=lambda e:[(r['family'],r['key'],r['data']) for r in e.records]
        assert project(b)==project(c) and b.sheet_master_returns==c.sheet_master_returns and b.walk_edges==c.walk_edges
        print('PASS deterministic continuation after reload',flush=True)
    e=init(ObservedEngine,True);e.event('immediate-sheet-expansion',[])
    for _ in range(4):e.event('ordered',[8])
    n=audit(e);fresh=[(g,f) for g,f,returns in e.observed if not returns]
    assert fresh and any(f=='paths' for g,f in fresh) and any(f=='roles' for g,f in fresh)
    print('PASS availability at original emit before explicit return:',len(fresh),'observations in',len({f for g,f in fresh}),'families',flush=True)
    print('32-tick structural run:',len(e.records),'records;',n,'eligible discoveries;',len(e.paths),'paths;',len(e.archives['cycles']),'cycles',flush=True)
    base=init(old.Engine,True)
    for _ in range(4):base.event('ordered',[8])
    assert base.states==e.states and len(base.archives['cycles'])==len(e.archives['cycles'])
    print('PASS matched master S/I state map and cycle count',flush=True)
    assert hashlib.sha256(Path(old.__file__).read_bytes()).hexdigest()==original
    print('PASS Stage 35 source unchanged:',original,flush=True)
    print('LIMIT: explicit returns for records without natural returns still use inherited end-of-command sweep; availability precedes it. No claim of universal execution or recognition.',flush=True)
if __name__=='__main__':main()
