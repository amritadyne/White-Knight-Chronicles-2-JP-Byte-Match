from gt import *
import itertools
exec(open(S+'/g17.py').read().split("O=[]")[0].split('from gt import *',1)[1])
O=[]
AD='static inline void sa(hkVector4& o, const hkVector4& a, const hkVector4& b) { o.v = vec_add(a.v, b.v); } '
P=[('ms.transform.t','a.motion->transform.t'),('ms.swept.c0','a.motion->swept.c0'),('ms.swept.c1','a.motion->swept.c1')]
for q in itertools.permutations(P):
    for m in itertools.product([0,1],repeat=3):
        for r in ['vector float r = rot(ms.transform, p); ','const hkMotionState* m = a.motion; vector float r = rot(ms.transform, p); ']:
            O.append(u.replace(L,r+' '.join(('%s.v = vec_add(r, %s.v);' if k else '%s.v = vec_add(%s.v, r);')%x for x,k in zip(q,m)).replace('a.motion',('m' if 'motion*' in r else 'a.motion'))+'\n'))
V('00dc2bb0',O,show=300)
