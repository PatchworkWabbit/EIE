import copy, random, tempfile, pathlib
import eie_foundation_v0_6_stage1 as m

e=m.Engine(); e.event('ordered',[64]); e.event('ordered',[64]); before=copy.deepcopy(e.records)
# Replay using the unchanged v0.5 event model.
m.replay(e.records)
print('PASS deterministic replay:',len(e.records),'records')
r=next(r for r in e.archives['relations'] if r['data']['kind']=='multiplication')
out=m.zero_out(e,r['gid']); assert out['verified_paths']; assert e.records==before
print('PASS read-only Z0 reconstruction: multiplication record',r['gid'],len(out['verified_paths']),'verified paths')
obj={'version':m.VERSION,'count':len(before),'head':before[-1]['hash'],'records':copy.deepcopy(before)}
missing=[r for r in before if r['family']!='events'][100:120]
ids={r['gid'] for r in missing};obj['records']=[r for r in obj['records'] if r['gid'] not in ids]
random.Random(6).shuffle(obj['records']); recovered=m.recover_preview(obj)
assert recovered['missing_structural_records']==[m.structural_record(r) for r in missing]
assert all('stamp' not in r and 'hash' not in r for r in recovered['missing_structural_records'])
print('PASS reconstructed 20 missing structural records from shuffled surviving records; no invented timestamps')
for name,bad in [('missing event',copy.deepcopy(obj)),('corrupted survivor',copy.deepcopy(obj))]:
    if name=='missing event':bad['records']=[r for r in bad['records'] if r['family']!='events']
    else:bad['records'][0]['data']['test_tamper']=True
    try:m.recover_preview(bad)
    except ValueError:print('PASS rejected',name)
    else:raise AssertionError(name)
assert e.records==before
print('PASS no changes to live records')
