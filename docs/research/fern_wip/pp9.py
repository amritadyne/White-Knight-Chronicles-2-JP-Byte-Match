import pp4,pp1
from pp4 import *
c0={k:v[0] for k,v in o1.items()}
P={'V':['a = A;','b = B;','c = C;','d = D;','e = E;'],'I':['h->sz = 0;','h->z2 = 0;','h->pos = 0;','@W','h->n = 0;','h->fl = fl;','h->t = t;']}
forms=['h->v.st(nv.a, nv.b, nv.c, nv.d, nv.e);','{ V tmp = nv; h->v.st(tmp.a, tmp.b, tmp.c, tmp.d, tmp.e); }','{ u32 A = nv.a, E = nv.e, B = nv.b, C = nv.c; u64 D = nv.d; h->v.st(A, B, C, D, E); }']
def G(f):
    def g(s):
        I=s['I'].replace('@W',f); return gm(dict(c0,I=I,V='} void st(u32 A, u32 B, u32 C, u64 D, u32 E) { '+s['V']))
    return g
if __name__=='__main__':
    for f in forms: pclimb.climb(a,P,G(f),T=33,seed=4)
