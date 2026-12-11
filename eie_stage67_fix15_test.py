"""Stage 67 tests. Ordinary run and exact replay, with capacity/ownership checks."""
from eie_stage65_fix14_test import module,init,fp,check
import gc, tempfile, subprocess, shutil, sys, json
from pathlib import Path
m=module('stage67','eie_foundation_v0_6_stage67_symbolic_wabbits.py')
p=module('stage66','eie_foundation_v0_6_stage66_zero_holders.py')
def start(mod):
 e=init(mod,True);e.event('zero-holder-enable',[]);return e
e=start(m);old=start(p)
e.event('ordered',[8]);old.event('ordered',[8]);check(fp(m,e)==fp(p,old),'historical Stage 66 prefix');del old;gc.collect()
e.event('symbolic-wabbits-enable',[])
for work in (16,24,32):
 e.event('ordered',[8]);print('SLICE',work,len(e.records),len(e.paths),json.dumps(e.symbolic_view()),flush=True)
 if work==16:
  with tempfile.TemporaryDirectory() as td:
   path=str(Path(td)/'test.json');m.write_atomic(path,{'version':m.VERSION,'count':len(e.records),'head':e.records[-1]['hash'],'records':e.records});m.write_atomic(path+'.head.json',m.checkpoint(e.records));f=m.load(path)
   check(f.records==e.records and f.symbolic_view()==e.symbolic_view(),'exact JSON/checkpoint reload, character-owned imprints');del f;gc.collect()
trials=[r for r in e.archives['shape_trials'] if 'symbolic_occurrences' in r['data']]
partial=[r for r in trials if None in r['data']['shape_sources']]
check(bool(partial),'ordinary partial symbolic occurrences')
for r in trials:
 d=r['data'];assert len(d['symbolic_occurrences'])==len(d['shape_slots'])
 for item,q,source in zip(d['symbolic_occurrences'],d['shape_slots'],d['shape_sources']):
  assert item['holder']==q and item['scope']==d['shape_record'] and item['resource']==(q if source is None else source)
  assert item['state']==('0u' if source is None else 'bound')
  assert r['gid'] in e.sheet_local_returns[q] and r['gid'] in e.sheet_master_returns
  assert d['symbolic_needed_capacity'] is None
  assert e.recall_resource(q,item['resource'])['record'] is e._existing(item['resource'])
  assert e.walk_edges[q,r['gid']]==e.walk_edges[r['gid'],q]
check(True,'all ordinary symbolic occurrences on original character and master sheets, reciprocal witness')
for q in e.shape_owner:
 sheet=e.symbolic_sheet(q)
 if sheet['first_u_imprint']:
  assert sheet['first_u_imprint'] in e.sheet_local_returns[q] and sheet['first_u_imprint']!=q
  first=e._existing(sheet['first_u_imprint'])
  assert any(o['holder']==q and o['state']=='0u' for o in first['data'].get('symbolic_occurrences',[])) or first['data'].get('symbolic_interaction',{}).get('from_zero') or first['data'].get('symbolic_interaction',{}).get('to_zero')
 assert sheet['needed_expression_capacity'] is None and sheet['earned_shape']==e.shape_owner[q]
 if sheet['first_denotation_imprint']:
  assert sheet['first_denotation_imprint'] in e.sheet_local_returns[q]
check(True,'first actual unassigned-use imprints are separate from earned birth')
check(True,'earned capacity references retained; expression capacity need remains unknown, not inferred')
check(True,'original resource recall through existing character links, no copied sheets')
print('PARTIAL',len(partial),'TRIALS',len(trials),'FIRST',json.dumps(partial[0]['data']['symbolic_occurrences']),flush=True)
print('SAMPLE',partial[0]['gid'],json.dumps(e.symbolic_sheet(partial[0]['data']['shape_slots'][0])['first_u_imprint']),flush=True)
check(len(e.core_definition_roles)==5 and e.operational_roles==set(e.roles.values()),'all five foundational definitions and earned role connections')
audit=m.emergence_audit(e);check(not audit['failed'],'independent mathematical proof audit');print('AUDIT',json.dumps(audit['counts']),flush=True)
check(bool(e.archives['operational_primitive_uses']) and bool(e.archives['recursive_splitter_uses']),'natural previous live execution and recursive splitter retained')
view=e.symbolic_view();f=m.replay(e.records);check(fp(m,e)==fp(m,f) and view==f.symbolic_view() and all(e.symbolic_sheet(q)==f.symbolic_sheet(q) for q in e.shape_owner),'complete ordinary deterministic replay and exact character sheet reconstruction');del f;gc.collect()
with tempfile.TemporaryDirectory() as td:
 file=Path(td)/'renamed.py';shutil.copyfile(m.__file__,file);check(m.BUILD_VERSION in subprocess.check_output([sys.executable,str(file),'--version'],text=True),'renamed version identity')
