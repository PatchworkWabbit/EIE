#!/usr/bin/env python3
"""Differential regression: active Stage 35 versus dead-code-only Stage 36."""
import hashlib,tempfile
from pathlib import Path
import eie_foundation_v0_6_stage35_character_links as old
import eie_foundation_v0_6_stage36_cleanup as new
from eie_foundation_v0_6_stage35_character_links_test import init,audit
REMOVED_FIELDS=set('add_witnesses address_first address_last address_successor address_visits completed_pairs expression_retry_cursor expression_retry_turn ordered_approach ordered_compress_cursor ordered_groups pair_offset pair_shell path_expanded pending_additions pending_splits relation_products role_cursor role_groups role_positions role_rel_cursors role_seed_cursor role_seen role_symbols role_value_seen subtraction_role_waiting subtraction_waiting workspace_role_pairs zero_apply_active'.split())
def compare(a,b):
    assert a.records==b.records, 'record mismatch'
    x={k:v for k,v in vars(a).items() if k not in REMOVED_FIELDS and k not in ('session','replaying')}
    y={k:v for k,v in vars(b).items() if k not in REMOVED_FIELDS and k not in ('session','replaying')}
    assert x.keys()==y.keys(), (x.keys()-y.keys(),y.keys()-x.keys())
    for k in x:assert x[k]==y[k], f'active state mismatch: {k}'
def main():
    source=Path(old.__file__); hash0=hashlib.sha256(source.read_bytes()).hexdigest()
    assert old.VERSION==new.VERSION and old.ARCHIVE==new.ARCHIVE and old.FAMILIES==new.FAMILIES and old.REF_FIELDS==new.REF_FIELDS
    assert old.EMERGENCE_RULES==new.EMERGENCE_RULES
    print('PASS archive schema, default filename, emergence rules unchanged',flush=True)
    a=init(old,True);b=init(new,True)
    for e in (a,b):e.event('character-links',[])
    compare(a,b)
    for i in range(8):
        a.event('ordered',[8]);b.event('ordered',[8]);compare(a,b)
        print(f'PASS identical records and retained state at {(i+1)*8} ticks: {len(b.records)} records, {len(b.paths)} paths, {len(b.archives["cycles"])} master cycles',flush=True)
    starts,reuses=audit(b);assert starts and reuses
    print('PASS original character/route audit',flush=True)
    with tempfile.TemporaryDirectory() as td:
        p=str(Path(td)/'archive.json');a=init(old);a.event('character-links',[]);a.event('ordered',[16]);old.save(a,p)
        b=new.load(p);compare(a,b)
        prefix=list(b.records);print('PASS load Stage 35 physical archive:',len(prefix),'stamped records',flush=True)
        b.event('ordered',[8]);b.event('catchup',[1]);assert b.records[:len(prefix)]==prefix
        new.save(b,p);c=new.load(p);compare(b,c)
        d=old.load(p);compare(c,d)
        print('PASS same-file continuation, catchup, forward and backward replay:',len(c.records),'stamped records',flush=True)
        audit(c)
        print('PASS character recall, reciprocal map, returned resources and route roles after reload',flush=True)
    assert hashlib.sha256(source.read_bytes()).hexdigest()==hash0
    print('PASS original source unchanged',flush=True)
    print('LIMIT: bounded regression, not a universal emergence or performance test. No changes to recognition, exploration or execution policies.',flush=True)
if __name__=='__main__':main()
