import pp4
from pp4 import *
c0={k:v[0] for k,v in o1.items()}
P={'I':['h->sz = 0;','h->z2 = 0;','h->pos = 0;','w->e = q->e;','h->n = 0;','h->fl = fl;','w->a = q->a;','w->b = q->b;','w->c = q->c;','w->d = q->d;','h->t = t;']}
def g(s): return gm(dict(c0,I='V* w = &h->v; const V* q = &nv; '+s['I']))
if __name__=='__main__':
    pclimb.climb(a,P,g,T=70,seed=4)
