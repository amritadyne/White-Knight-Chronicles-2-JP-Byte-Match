import pn4,pn3
from pn4 import *
import itertools
W=[]
for w in itertools.permutations(['m = 0;','c = 0;','w.nx = 0;','w.n = 0;','w.er = 0;','w.mx = n;']): 
    if w.index('w.nx = 0;')<w.index('w.n = 0;')<w.index('w.er = 0;'): W.append('Wt(u32 n) { %s }'%' '.join(w))
W+=['Wt(u32 n) : c(0), w(n), m(0) {}','Wt(u32 n) : m(0), c(0), w(n) {}','Wt(u32 n) : c(0), w(n) { m = 0; }']
o6['W']=W
o6['K']=['struct Nd { u32 nx; u32 n; u32 mx; int er; Nd() {} Nd(u32 k) : nx(0), n(0), mx(k), er(0) {} };']
o6['I']=['Wt z(n);']
o6['G']+=['int r = q->e212; if (r != 0) return r; return q->e68;','if (int r = q->e212) return r; return q->e68;','int r; r = q->e212; if (r != 0) return r; return q->e68;','if (q->e212 != 0) return q->e212; else return q->e68;','int r = q->e68; if (q->e212) r = q->e212; return r;','if (q->e212 == 0) return q->e68; return q->e212;','return *(const int*)&q->e212 ? q->e212 : q->e68;','return or_((int*)&q->e212, (int*)&q->e68);']
o6['P']+=['if (unlikely(qs == 0)) return 0x8001070a; if (likely(n == 1)) { if (unlikely(*qs == 0)) return 0x8001070a; if (dn(*qs)) { Q* q = *qs; if (q->e212) return q->e212; return q->e68; } }','if (unlikely(qs == 0) || (likely(n == 1) && unlikely(*qs == 0))) return 0x8001070a; if (likely(n == 1) && dn(*qs)) { Q* q = *qs; if (q->e212) return q->e212; return q->e68; }','if (unlikely(qs == 0) || (likely(n == 1) && unlikely(*qs == 0))) return 0x8001070a; if (likely(n == 1) && dn(*qs)) { Q* q = *qs; int r = q->e212; if (r == 0) r = q->e68; return r; }']
pn3.B6=pn3.B6.replace('Wt(u32 n) : c(0), w(n) { m = 0; }','@W').replace('static inline int er','static inline int or_(const int* a, const int* b) { if (*a) return *a; return *b; }\nstatic inline int er')
def g7(c):
    return g6(c).replace('@W',c['W'])
if __name__=='__main__': desc(a4,o6,g7,90)
