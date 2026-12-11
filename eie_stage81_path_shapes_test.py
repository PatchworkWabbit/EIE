from eie_stage78_directional_test import start as boot,verify
from eie_stage75_fix19bc_test import module,fp,check
from eie_stage76_fix19d_test import xy
import gc,sys
m=module('stage81','eie_foundation_v0_6_stage81_path_shapes.py')
old=module('stage80','eie_foundation_v0_6_stage80_local_wabbits.py')
def start(mod=m,active=True):
 e=boot(mod);e.event('compatible-continuation-enable',[]);e.event('local-wabbits-enable',[])
 if active:e.event('path-shapes-enable',[])
 return e

def audit(e):
 for g,strokes in e.path_shape_strokes.items():
  v=e.path_shape(g);recipe=v['recipe'];actual=[];t=0
  for a in recipe:
   if a=='I':t=(t+1)%4
   else:actual.append(m.DIRECTIONS[t])
  assert tuple(actual)==strokes
  assert tuple(v['trace'][-1]['coordinate'])==xy(recipe)[:2] and v['trace'][-1]['orientation']==m.DIRECTIONS[xy(recipe)[2]]
  for q in v['same_shape_paths']:assert e.path_shape_strokes[q]==strokes
  for q in v['rotated_shape_paths']:
   other=e.path_shape_strokes[q];assert len(other)==len(strokes) and other!=strokes
   offsets={(m.DIRECTIONS.index(b)-m.DIRECTIONS.index(a))%4 for a,b in zip(strokes,other)};assert len(offsets)==1
  for q in v['witness_links']:
   if q is not None:assert e.recall_resource(g,q)['direct_resource'] and e.recall_resource(q,g)['direct_resource']
 for r in e.archives['shape_trials']:
  d=r['data']
  for o,q,src in zip(d.get('symbolic_occurrences',[]),d['shape_slots'],d['shape_sources']):
   if not o.get('path_symbol_mode'):continue
   assert o['name']=='holder#'+str(q)
   if src is None:assert o['display']=='u' and not o.get('shape_path_reference')
   elif src in e.path_shape_strokes and e.path_shape_strokes[src]:
    assert o['shape_path_reference']==src and o['resource']==src
    assert e.recall_resource(q,src)['direct_resource']
 return e.path_shape_view()

def controlled():
 e=start();e.event('ordered',[8]);ids={r:e.walk(r)[0] for r in ('SIS','ISIS','IISIS','IIISIS','SISII','SSIIS','S','SIIS','ISIIIS')}
 e._drain_arrivals();e._shape_index_arrivals()
 a=e.path_shape(ids['SIS']);assert {ids[r] for r in ('ISIS','IISIS','IIISIS')}<=set(a['rotated_shape_paths']);assert ids['SISII'] in a['same_shape_paths']
 assert ids['SSIIS'] not in e.path_shape(ids['S'])['same_shape_paths'] and xy('SSIIS')[:2]==xy('S')[:2]
 assert e.path_shape(ids['SIIS'])['strokes']==['0+','-0'] and xy('SIIS')[:2]==(0,0)
 assert xy('SIS')[:2]==xy('ISIIIS')[:2] and ids['ISIIIS'] not in a['same_shape_paths']
 shape=next(q for q,n in e._expression_compatible_shapes([ids['SIS'],ids['ISIS']]) if n==2)
 trial=e._shape_candidate(shape,[ids['SIS'],ids['ISIS']]);d=e._existing(trial)['data'];assert [o['shape_path_reference'] for o in d['symbolic_occurrences']]==[ids['SIS'],ids['ISIS']]
 for q in d['shape_slots']:e.symbolic_sheet(q)
 print('CONTROLLED PATHS',ids,flush=True);print('SHAPE SLOT TRIAL',trial,d['symbolic_occurrences'],flush=True)
 def apply(name,anchor):
  role=e.roles[name];k=m.canonical([role,[anchor]])
  sh,n=next((q,n) for q,n in e._expression_compatible_shapes([role,anchor]) if n>=2)
  seq=[role,anchor]+[None]*(n-2);t=e._shape_candidate(sh,seq,symbolic_needed_capacity=2)
  item=(sh,t,tuple(seq),None,0,2,role,(anchor,));waiting=e.nested_waiting.setdefault(k,[])
  if item not in waiting:waiting.append(item)
  for w,out in tuple(e.shape_known_all.get(k,[])):e._nested_match(item,w,out)
  e._workspace_offer(sh,t,tuple(seq),None,0,2,role,[anchor])
  for _ in range(30):
   opts=e.shape_known_all.get(k,[])
   if opts:
    w,out=opts[0];assert ('shape_applications',m.canonical([sh,t,w])) in e.keys
    assert e._existing(t)['data']['symbolic_occurrences'][1]['shape_path_reference']==anchor
    return w,out[0],t
   tag=('earned-turn',anchor) if name=='hI' else anchor
   i=next(i for i,q in enumerate(e.live_waiting) if q[2]==role and q[3]==tag)
   e.live_waiting.rotate(-i);e._workspace_live()
  raise AssertionError('No witnessed application')
 w,b,t=apply('hI',ids['SIS']);assert e.path_shape_strokes[b]==e.path_shape_strokes[ids['SIS']] and xy(e.path_shape(b)['recipe'])==(1,1,3)
 w2,c,t2=apply('S',b);assert e.path_shape_strokes[c]==('0+','i0','-i0') and xy(e.path_shape(c)['recipe'])==(1,0,3)
 print('PASS shape-backed operand continuation',ids['SIS'],'hI',b,'S',c,'witnesses',w,w2,'trials',t,t2,flush=True)
 print('CONTROLLED AUDIT',audit(e),flush=True);check(not m.emergence_audit(e)['failed'],'controlled independent math audit')

def ordinary(n):
 e=start()
 for i in range(8,n+1,8):
  e.event('ordered',[8]);print('SLICE',i,len(e.records),e.path_shape_view(),e.local_wabbit_view(),flush=True)
 print('ORDINARY AUDIT',audit(e),flush=True);check(len(e.core_definition_roles)==5 and e.operational_roles==set(e.roles.values()),'all five core links and role coverage');check(not m.emergence_audit(e)['failed'],'ordinary independent mathematical audit');verify(e)
 v=e.path_shape_view();f=m.replay(e.records);check(fp(m,f)==fp(m,e) and f.path_shape_view()==v and f.path_shape_strokes==e.path_shape_strokes,'ordinary deterministic replay and shape reconstruction');del f,e;gc.collect()
if __name__=='__main__':
 if 'controlled' in sys.argv:controlled()
 elif 'compat' in sys.argv:
  a=start(m,False);b=start(old,False);a.event('ordered',[8]);b.event('ordered',[8]);check(fp(m,a)==fp(old,b),'Stage 80 historical prefix');del b;gc.collect();a.event('path-shapes-enable',[]);a.event('ordered',[8]);print('UPGRADE',audit(a),flush=True);f=m.replay(a.records);check(fp(m,a)==fp(m,f),'upgraded historical prefix replay')
 else:ordinary(int(sys.argv[1]) if len(sys.argv)>1 else 32)
