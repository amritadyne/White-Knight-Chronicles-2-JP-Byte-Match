import pn5
from pn5 import *
F.clear(); c0=dict({k:v[0] for k,v in o6.items()},E=o6['E'][2],L=o6['L'][3],P=o6['P'][1],W=o6['W'][76]); L=[]
Gs=o6['G']
Ps=[o6['P'][1],o6['P'][0],o6['P'][3]]+['if (unlikely(qs == 0) || (likely(n == 1) && unlikely(*qs == 0))) return 0x8001070a; if (likely(n == 1) && dn(*qs)) { Q* q = *qs; %s }'%g for g in Gs[:9]]+['int r; if (unlikely(qs == 0) || (likely(n == 1) && unlikely(*qs == 0))) return 0x8001070a; if (likely(n == 1) && dn(*qs)) { r = (*qs)->e212; if (r != 0) return r; return (*qs)->e68; }','if (unlikely(qs == 0) || (likely(n == 1) && unlikely(*qs == 0))) return 0x8001070a; if (likely(n == 1) && dn(*qs)) { int r = (*qs)->e212; if (r == 0) r = (*qs)->e68; return r; }']
for p in Ps:
  for g in Gs:
    if 'er(' not in p and g!=Gs[0]: continue
    s=g7(dict(c0,P=p,G=g))
    for v in range(6):
        t=s
        if v in(1,4,5): t=t.replace('u32 e212;','int e212;').replace('u32 e68;','int e68;')
        if v in(2,4): t=t.replace('static inline int er','static inline u32 er')
        if v==3: t=t.replace('u32 e212;','volatile u32 e212;').replace('u32 e68;','volatile u32 e68;')
        if v==5: t=t.replace('static inline int er(Q* q)','static inline int er(const Q* q)').replace('int r = q->e212','const int& r = q->e212')
        L.append(t)
add(a4,L)
if __name__=='__main__': run(700)
