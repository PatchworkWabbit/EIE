#!/usr/bin/env python3
"""Closed-expression result reuse: no mathematical law supplied."""
import hashlib, tempfile, sys
from pathlib import Path
import eie_foundation_v0_6_stage40_fix4_execution as old
import eie_foundation_v0_6_stage41_fix4_nested as new
from eie_foundation_v0_6_stage40_fix4_execution_test import init,structure

def indexed(e):
    return [(w,v) for w,v in e.shape_by_witness.items() if e._existing(w)['family']=='nested_candidates' and v[0]==e.roles.get('boundary')]

def parent_reuses(e):
    return [r for r in e.archives['nested_reuses'] if r['data']['applied_role']==e.roles.get('boundary') and e._existing(r['data']['nested_witness'])['family']=='nested_candidates']

def check_parent(e):
    for r in parent_reuses(e):
        d=r['data'];w=e._existing(d['nested_witness']);role,ins,outs=e.shape_by_witness[w['gid']]
        assert role==e.roles['boundary'] and outs==w['data']['application_outputs']
        assert d['application_inputs']==ins and d['application_outputs']==outs
        whole=e._closed_record(ins[0]);assert whole is not None
        assert e._existing(whole)['data']['shape_application']==w['data']['nested_trial']!=d['nested_trial']
        assert whole in e.sheet_master_returns and ins[0] in e.sheet_master_returns

def stats(e):
    slots={q for r in e.archives['shape_splits'] for q in r['data']['shape_slots']}
    return {'records':len(e.records),'paths':len(e.paths),'cycles':len(e.archives['cycles']), 'earned_slots':len(slots),'max_single_split':max((len(r['data']['shape_slots']) for r in e.archives['shape_splits']),default=0), 'closed_expressions':sum(bool(r['data'].get('closed_expression')) for r in e.archives['shape_merges']),'closed_result_witnesses':len(indexed(e)), 'parent_reuses':len(parent_reuses(e)), 'nested_queue':len(e.nested_queue),'live_queue':len(e.live_waiting),'registered_roles':len(e.roles),'lifecycle_roles':len(e.live_lifecycle)}

def main():
    before=hashlib.sha256(Path(old.__file__).read_bytes()).hexdigest()
    if '--physical-only' not in sys.argv:
        a=init(old.Engine,True);b=init(new.Engine,True)
        for e in (a,b):e.event('structural-execution-enable',[])
        b.event('closed-result-reuse-enable',[])
        for _ in range(4):
            a.event('ordered',[8]);b.event('ordered',[8]);assert a.states==b.states
        assert indexed(b);check_parent(b)
        print('PASS matched 32 ticks; original primitive map unchanged',flush=True)
        print('Stage 40:',stats(a),flush=True);print('Stage 41:',stats(b),flush=True)
        print('Autonomous enclosing-expression result reuse observed:',bool(parent_reuses(b)),flush=True)
    if '--structural-only' in sys.argv:return
    with tempfile.TemporaryDirectory() as td:
        p=str(Path(td)/'archive.json');a=init(old.Engine);a.event('structural-execution-enable',[]);a.event('ordered',[8]);old.save(a,p)
        b=new.load(p);prefix=list(b.records);assert prefix==a.records
        b.event('closed-result-reuse-enable',[]);assert b.records[:len(prefix)]==prefix
        print('PASS same-file activation; historical records unchanged:',len(prefix),flush=True)
        w,(role,ins,outs)=indexed(b)[0];context=ins[0]
        # Direct construction test uses an actual previously earned closed
        # expression and its actual boundary witness. No result injected.
        sh=next(r for r in b.archives['shape_splits'] if len(r['data']['shape_slots'])==2)
        slots=sh['data']['shape_slots'];config=[context,b.roles['split']]
        for slot,q in zip(slots,config):b.event('zero-bind',[slot,q])
        b.event('shape-evaluate',[sh['gid']]);trial=b.keys[('shape_trials',new.canonical(['manual-workspace',sh['gid'],config]))]
        for slot in slots:b.event('zero-release',[slot])
        for i in range(16):
            if any(r['data']['nested_trial']==trial for r in parent_reuses(b)):break
            b.event('catchup',[1])
        matches=[r for r in parent_reuses(b) if r['data']['nested_trial']==trial]
        assert matches;check_parent(b)
        print('PASS direct nested operand test:',context,'->',outs,'in enclosing trial',trial,'reduction',matches[0]['gid'],flush=True)
        assert b.states==a.states
        new.save(b,p);c=new.load(p);assert c.records==b.records and c.shape_by_witness==b.shape_by_witness and c.nested_waiting==b.nested_waiting
        print('PASS physical same-file replay:',len(c.records),'stamped records',flush=True)
        b.event('ordered',[1]);c.event('ordered',[1]);assert structure(b)==structure(c)
        print('PASS deterministic continuation',flush=True)
    assert hashlib.sha256(Path(old.__file__).read_bytes()).hexdigest()==before
    print('PASS Stage 40 unchanged:',before,flush=True)
    print('LIMIT: boundary candidate reuse only; no arbitrary callable composition, no new capacity or mathematical law. Direct construction is not autonomous discovery.',flush=True)
if __name__=='__main__':main()
