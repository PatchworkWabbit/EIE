from eie_stage78_directional_test import start,m,xy,verify

def apply(e, name, anchor):
    role=e.roles[name]; key=m.canonical([role,[anchor]])
    shape,n=next((q,n) for q,n in e._expression_compatible_shapes([role,anchor]) if n>=2)
    seq=[role,anchor]+[None]*(n-2)
    t=e._shape_candidate(shape,seq,symbolic_needed_capacity=2)
    item=(shape,t,tuple(seq),None,0,2,role,(anchor,))
    waiting=e.nested_waiting.setdefault(key,[])
    if item not in waiting:waiting.append(item)
    for w,outs in tuple(e.shape_known_all.get(key,[])):e._nested_match(item,w,outs)
    e._workspace_offer(shape,t,tuple(seq),None,0,2,role,[anchor])
    for _ in range(30):
        opts=e.shape_known_all.get(key,[])
        if name=='hI':opts=[(g,out) for g,out in opts if e._existing(g)['data'].get('turn_role')==role]
        if opts:
            g,outs=opts[0]
            assert ('shape_applications',m.canonical([shape,t,g])) in e.keys
            return g,outs[0],t
        target=('earned-turn',anchor) if name=='hI' else anchor
        i=next(i for i,q in enumerate(e.live_waiting) if q[2]==role and q[3]==target)
        e.live_waiting.rotate(-i);e._workspace_live()
    raise AssertionError('missing result')

e=start(m);e.event('ordered',[8]);a,_=e.walk('SSS');e._drain_arrivals();e._shape_index_arrivals()
assert xy(e._existing(a)['data']['recipe'])==(3,0,0)
g,b,t=apply(e,'hI',a)
assert e._existing(b)['data']['recipe']=='SSSII'
assert xy(e._existing(b)['data']['recipe'])==(3,0,2)
h,c,u=apply(e,'S',b)
assert e._existing(c)['data']['recipe']=='SSSIIS'
assert xy(e._existing(c)['data']['recipe'])==(2,0,2)
print('Initial',a,e._existing(a)['data'])
print('Half-turn trial',t,'witness',g,'path',b,e._existing(b)['data'])
print('Step trial',u,'witness',h,'path',c,e._existing(c)['data'])
print('Turn evidence',e._existing(g)['data'])
print('PASS exact SSS hI S via earned workspace execution; both shape applications verified')
verify(e)
assert not m.emergence_audit(e)['failed']
print('PASS directional verifier and independent mathematical audit')
