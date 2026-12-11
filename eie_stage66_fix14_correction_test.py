from eie_stage65_fix14_test import module,init,fp,check
import gc,shutil,tempfile,subprocess,sys
from pathlib import Path
m=module('stage66','eie_foundation_v0_6_stage66_zero_holders.py')
p=module('stage65','eie_foundation_v0_6_stage65_unassigned_slots.py')
a=init(m,True);b=init(p,True)
a.event('ordered',[8]);b.event('ordered',[8]);check(fp(m,a)==fp(p,b),'Stage 65 historical prefix (8 units)');del b;gc.collect()
n=len(a.records);a.event('zero-holder-enable',[]);check(len(a.records)==n+1,'activation creates only event')
for work in (16,24,32):
 a.event('ordered',[8]);print('SLICE',work,len(a.records),len(a.paths),a.holder_view(),flush=True)
trials=[r for r in a.archives['shape_trials'] if '0u' in r['data'].get('holder_states',[])]
check(bool(trials) and all(r['data']['holder_states']==['0u' if q is None else 'bound' for q in r['data']['shape_sources']] for r in trials),'ordinary partial 0u trials')
root=a.paths[''];print('NATURAL SELF',sum(r['data'].get('holder_before')=='0u' and r['data']['slot_record']==r['data']['source_record'] for r in a.archives['zero_bindings']),'ROOT',sum(r['data'].get('holder_before')=='0u' and r['data']['source_record']==root for r in a.archives['zero_bindings']),'PARTIAL',len(trials),flush=True)
check(len(a.core_definition_roles)==5 and a.operational_roles==set(a.roles.values()),'five foundational definitions and earned roles retained')
check(not m.emergence_audit(a)['failed'],'mathematical audit')
f=m.replay(a.records);check(fp(m,f)==fp(m,a) and f.holder_view()==a.holder_view(),'full deterministic replay');del f;gc.collect()
shape=next(g for g in a.holder_view()['five_slot_shapes'] if all(q not in a.zero_active for q in a._existing(g)['data']['shape_slots']) and (g not in a.coordinate_contexts or g in a.coordinate_ready));slots=a._existing(shape)['data']['shape_slots'];q=slots[0];birth=a._existing(q).copy()
for source,kind in [(q,'self'),(root,'zero'),(a.roles['S'],'resource')]:
 v=a.holder_state(q);assert v['state']=='0u' and v['effective_resource']==q and v['zero_origin']==root and v['binding'] is None
 g=a._associate(q,source,association_family=a._existing(source)['family'],shape_record=shape)
 v=a.holder_state(q);assert v['source']==source and v['association_kind']==kind and v['binding']==g and v['zero_origin']==root
 a._return_zero(q,g,source,[source] if source==root else [],'controlled zero lifecycle');a._release_zero(q)
check(a._existing(q)==birth and a.holder_state(q)['state']=='0u','controlled self, root zero and S associations return to original holder')
trial=a._shape_candidate(shape,[q,'0u',a.roles['S'],'u',root]);d=a._existing(trial)['data'];check(d['shape_sources']==[q,None,a.roles['S'],None,root] and d['holder_states']==['bound','0u','bound','0u','bound'],'controlled five positions with self, zero and unassigned')
print('CONTROLLED',shape,slots,trial,flush=True)
with tempfile.TemporaryDirectory() as td:
 file=Path(td)/'renamed.py';shutil.copyfile(m.__file__,file);check(m.BUILD_VERSION in subprocess.check_output([sys.executable,str(file),'--version'],text=True),'renamed version identity')
