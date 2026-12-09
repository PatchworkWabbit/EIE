#!/usr/bin/env python3
"""Stage 40 structural execution regression, not mathematical emergence."""
import hashlib,tempfile,sys
from pathlib import Path
import eie_foundation_v0_6_stage39_fix3_expressions as old
import eie_foundation_v0_6_stage40_fix4_execution as new
COMMANDS=('zero-enable','zn-enable','role-enable','expression-enable','shape-enable','return-coverage','knowledge-connect','knowledge-reuse','resource-availability','slot-availability','character-links','immediate-sheet-expansion','closed-expression-enable')
def init(cls,structural=False):
    e=cls(replay=structural)
    for cmd in COMMANDS:e.event(cmd,[])
    return e
def structure(e):return [(r['family'],r['key'],r['data']) for r in e.records]
def executions(e):return [r for r in e.archives['workspace_executions'] if r['data']['kind'] in ('live structural split/merge','existing structural witness recall')]
def check(e,r):
    d=r['data'];inputs=d['workspace_input'];outputs=d['workspace_outputs'];role=d['workspace_role']
    result=e._existing(d['workspace_evidence'][0]);mirror=e._existing(d['workspace_mirror'])['data']
    assert e.shape_by_witness[r['gid']]==(role,inputs,outputs)
    assert (r['gid'],outputs) in e.shape_known_all[new.canonical([role,inputs])]
    assert r['gid'] in e.sheet_master_returns
    assert mirror['workspace_outputs']==outputs and mirror['workspace_before']==mirror['workspace_after']==[]
    assert not any(q in e.zero_active for q in d['workspace_slots'])
    for q in inputs+outputs:assert (r['gid'],q) in e.walk_edges
    if role==e.roles['merge']:
        assert result['data']['closed_expression'] and result['data']['shape_components']==inputs
        assert outputs==[result['data']['output_context']]
    else:
        assert role==e.roles['split'] and result['family']=='core_splits'
        assert outputs==result['data']['core_parts']
        assert e._closed_record(inputs[0])==result['data']['core_whole']
    if d['kind']=='live structural split/merge':assert d['workspace_actions']
    print('PASS execution #'+str(r['gid']),e._existing(role)['data']['name'],inputs,'->',outputs,'kind:',d['kind'],flush=True)
def main():
    before=hashlib.sha256(Path(old.__file__).read_bytes()).hexdigest()
    if "--physical-only" not in sys.argv:
        a=init(old.Engine,True);b=init(new.Engine,True);b.event('structural-execution-enable',[])
        for i in range(10):
            a.event('ordered',[8]);b.event('ordered',[8]);assert a.states==b.states
        xs=executions(b);assert any(r['data']['workspace_role']==b.roles['merge'] and len(r['data']['workspace_input'])>=2 for r in xs)
        for r in xs:check(b,r)
        print('PASS autonomous matched 80 ticks:',len(b.records),'records;',len(b.paths),'paths;',len(b.archives['cycles']),'master cycles;',len(xs),'structural executions; original master map identical',flush=True)
    if "--structural-only" in sys.argv:return
    with tempfile.TemporaryDirectory() as td:
        path=str(Path(td)/'archive.json');a=init(old.Engine);a.event('ordered',[8]);old.save(a,path)
        b=new.load(path);prefix=list(b.records);assert a.records==prefix
        b.event('structural-execution-enable',[]);assert b.records[:len(prefix)]==prefix
        print('PASS Stage 39 archive loaded and original prefix preserved:',len(prefix),flush=True)
        cl=next(r for r in b.archives['shape_merges'] if r['data'].get('closed_expression'))
        sh=next(r for r in b.archives['shape_splits'] if len(r['data']['shape_slots'])==2)
        slots=sh['data']['shape_slots'];source=cl['data']['output_context'];parts=cl['data']['shape_components']
        for slot,q in zip(slots,[b.roles['split'],source]):b.event('zero-bind',[slot,q])
        b.event('shape-evaluate',[sh['gid']])
        for slot in slots:b.event('zero-release',[slot])
        for _ in range(8):
            b.event('catchup',[1]);xs=[r for r in executions(b) if r['data']['workspace_role']==b.roles['split']]
            if xs:break
        assert xs and xs[0]['data']['workspace_outputs']==parts
        for r in xs:check(b,r)
        assert b.states==a.states
        print('PASS direct expression split through ordinary nested workspace, no frontier advancement',flush=True)
        new.save(b,path);c=new.load(path)
        assert c.records==b.records and c.walk_edges==b.walk_edges and c.shape_by_witness==b.shape_by_witness
        print('PASS physical replay and same-file reload:',len(c.records),'stamped records',flush=True)
        b.event('ordered',[1]);c.event('ordered',[1]);assert structure(b)==structure(c)
        print('PASS deterministic continuation:',len(c.records),'records',flush=True)
    assert hashlib.sha256(Path(old.__file__).read_bytes()).hexdigest()==before
    print('PASS original Stage 39 unchanged:',before,flush=True)
    print('LIMIT: live dispatch adds structural split/merge only; arbitrary operational roles or composed functions are not universally executable. Other unresolved spans retain original nested waiting index. No independent mathematical discovery asserted. Physical persistence tested on bounded direct split archive; autonomous run structural timing mode.',flush=True)
if __name__=='__main__':main()
