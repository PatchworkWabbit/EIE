from eie_stage78_directional_test import start as boot,verify
from eie_stage75_fix19bc_test import module,fp,check
from eie_stage76_fix19d_test import xy
import sys,gc
m=module('stage80','eie_foundation_v0_6_stage80_local_wabbits.py')
def start(active=True):
 e=boot(m);e.event('compatible-continuation-enable',[])
 if active:e.event('local-wabbits-enable',[])
 return e

def audit(e):
 returned={g:r for r in e.archives['zero_returns'] for g in r['data'].get('mission_witnesses',[])}
 rows=[r for r in e.archives['constructor_transitions'] if 'mission_role' in r['data']]
 for r in rows:
  d=r['data'];g=r['gid'];owner=d['spring_owner'];role=d['mission_role'];a=d['mission_anchor'];p=d['spring_path'];contract=e._turn_contract(role);actions=contract[2] if contract else e._operational_action(role,a)[0];ar=e._existing(a)['data']['recipe'];pr=e._existing(p)['data']['recipe'];assert pr==ar+actions
  assert xy(pr)==xy(ar+actions)
  assert g in returned and returned[g]['data']['master_update_owner']==owner
  assert returned[g]['gid'] in e.sheet_master_returns[g]
  assert g in e.sheet_local_returns[owner]
  assert any(out==[p] for _,out in e.shape_known_all.get(m.canonical([role,[a]]),())),(g,role,a,p)
  if d['mission_peer'] is not None:
   assert d['mission_peer']!=owner and e._existing(d['mission_peer_return'])['data']['master_update_owner']==d['mission_peer']
   assert d['mission_peer_step'] in e._existing(d['mission_peer_return'])['data']['mission_witnesses']
   assert e.recall_resource(owner,d['mission_peer_step'])['direct_resource']
  if g==rows[0]['gid'] or (d['mission_peer'] is not None and g<rows[0]['gid']+3000):print('MISSION',g,owner,ar,actions,pr,'peer',d['mission_peer'],'return',returned[g]['gid'],flush=True)
 inherited=[r for r in e.archives['zn_inheritance_uses'] if e._existing(r['data']['inherit_return'])['data'].get('mission_witnesses')]
 print('INHERITED MISSION RETURNS',len(inherited),[(r['gid'],r['data']['inherit_owner'],r['data']['inherit_return']) for r in inherited[:5]],flush=True)
 assert rows
 print('DISTINCT MISSION OWNERS',len({r['data']['spring_owner'] for r in rows}), 'learning owners',len(e.learning_lineage),flush=True)
 return len(rows),len(inherited)

def ordinary(n):
 e=start()
 for i in range(8,n+1,8):
  e.event('ordered',[8]);print('SLICE',i,len(e.records),'paths',len(e.paths),'roles',len(e.roles),'missions',e.local_wabbit_view(),flush=True)
 check(len(e.core_definition_roles)==5 and e.operational_roles==set(e.roles.values()),'all five foundational and earned role links')
 verify(e);a=m.emergence_audit(e);check(not a['failed'],'independent mathematical proof audit');print('AUDIT',a['counts'],flush=True)
 print('MISSION AUDIT',audit(e),flush=True)
 f=m.replay(e.records);check(fp(m,f)==fp(m,e) and f.local_wabbit_view()==e.local_wabbit_view(),'full deterministic replay');del f;gc.collect()
 print('FINAL',len(e.records),len(e.paths),len(e.roles),e.local_wabbit_view(),flush=True)
if __name__=='__main__':ordinary(int(sys.argv[1]) if len(sys.argv)>1 else 32)
