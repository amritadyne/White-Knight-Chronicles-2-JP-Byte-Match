from gt import *
G='/home/user/land/src/game/'
exec(open(S+'/g16.py').read().split("import itertools")[0].split('from gt import *')[1])
import itertools
O=[]
AD='static inline void sa(hkVector4& o, const hkVector4& a, const hkVector4& b) { o.v = vec_add(a.v, b.v); } '
P=[('ms.transform.t','a.motion->transform.t'),('ms.swept.c0','a.motion->swept.c0'),('ms.swept.c1','a.motion->swept.c1')]
for q in itertools.permutations(P):
    for d in ['hkVector4 d; d.v = rot(ms.transform, p); ']:
        O.append(u.replace('extern "C" void fn_',AD+'extern "C" void fn_').replace(L,d+' '.join('sa(%s, %s, d);'%x for x in q)+'\n'))
        O.append(u.replace('extern "C" void fn_',AD+'extern "C" void fn_').replace(L,d+' '.join('sa(%s, d, %s);'%x for x in q)+'\n'))
    r='vector float r = rot(ms.transform, p); '
    O.append(u.replace(L,r+' '.join('%s.v = vec_add(r, %s.v);'%x for x in q)+'\n'))
    O.append(u.replace(L,r+' '.join('vector float x%d = %s.v;'%(i,x[1]) for i,x in enumerate(q))+' '.join('%s.v = vec_add(x%d, r);'%(x[0],i) for i,x in enumerate(q))+'\n'))
    for w in itertools.permutations(range(3)):
        O.append(u.replace(L,r+' '.join('vector float x%d = vec_add(%s.v, r);'%(i,x[1]) for i,x in enumerate(q))+' '.join('%s.v = x%d;'%(q[i][0],i) for i in w)+'\n'))
V('00dc2bb0',O,show=1200)
