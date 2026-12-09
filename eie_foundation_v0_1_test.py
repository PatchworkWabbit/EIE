import sys,importlib.util, tempfile, os, copy
spec=importlib.util.spec_from_file_location('eie',os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_1.py')); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
with tempfile.TemporaryDirectory() as tmp:
 p=os.path.join(tmp,'archive.json'); e=m.Engine(); e.event('run',[4,64,7]); m.save(e,p)
 assert [r['data']['orientation'] for r in e.archives['orientations']]==list(m.DIRECTIONS)
 assert e.states['IIII']==m.ROOT and e.states['I']!=m.ROOT
 assert e.states['SSIISS']==('-0','','','','')
 assert e.states['IS'][2]=='1' and e.states['IIS'][3]=='1' and e.states['IIIS'][4]=='1'
 assert e.archives['splitters'][0]['data']['expanded']=='00111101111'
 assert any(r['data']['symbols']=='44' for r in e.archives['mergers'])
 assert any(r['data']['symbols']=='11111111' for r in e.archives['mergers'])
 assert any(r['data']['block']=='S' and r['data']['repeat_units']=='1111' and r['data']['result_units']=='1111' for r in e.archives['products'])
 assert e.archives['slots'][0]['data']['closure']['gap_recipe']=='IISSIII'
 assert all(e.archives[x] for x in ['roles','tangents','deadlocks','approaches','differences','groups'])
 print('INITIAL',len(e.records),{x:len(e.archives[x]) for x in m.FAMILIES})
 e=m.load(p); e.event('slot',['SS','I',0]); assert any(r['data']['status']=='requested' for r in e.archives['wanted']); assert any(r['data']['status']=='found' for r in e.archives['wanted'])
 # Truly unresolved relation, then close it with a deeper search.
 e.event('slot',['SSS','II',0]); n=len(e.archives['wanted']); assert e.archives['wanted'][-1]['data']['status']=='requested'
 e.event('slot',['SSS','II',7]); assert len(e.archives['wanted'])==n+1 and e.archives['wanted'][-1]['data']['status']=='found'
 e.event('want',['SSSSSSSSSSSSSSSSSSSS']); assert e.archives['wanted'][-1]['data']['status']=='requested'
 m.save(e,p); assert os.path.exists(p+'.bak'); e=m.load(p); e.event('run',[5,64,7]); m.save(e,p); m.load(p)
 print('RESTART',len(e.records),'wanted events',len(e.archives['wanted']))
 for mode in ('payload','hash','truncation','rehashed_payload','clock','rehashed_event'):
  rec=copy.deepcopy(e.records)
  if mode=='payload': rec[15]['data']['x']=1
  if mode=='hash': rec[15]['hash']='bad'
  if mode=='truncation': rec.pop()
  if mode=='rehashed_payload': rec[15]['data']['x']=1
  if mode=='clock': rec[15]['stamp']['monotonic_ns']=0
  if mode=='rehashed_event': next(r for r in rec if r['family']=='events')['data']['args'][1]=1
  if mode.startswith('rehashed') or mode=='clock':
   prev='GENESIS'
   for r in rec:
    r['previous_hash']=prev; r.pop('hash'); r['hash']=m.digest(r);prev=r['hash']
  try: m.replay(rec)
  except (ValueError,KeyError) as ex: print('DETECTED',mode,str(ex))
  else: raise AssertionError('Tampering missed: '+mode)
 print('ALL CHECKS PASSED')
