import pp4,itertools
from pp4 import *
c0={k:v[0] for k,v in o1.items()}
St=['h->sz = 0;','h->z2 = 0;','h->pos = 0;','h->v.set(&nv);','h->n = 0;','h->fl = fl;','h->t = t;']
L=[]
for p in itertools.permutations(St):
    if p.index(St[0])<p.index(St[1])<p.index(St[2]) :
        for v in ('e = p->e; a = p->a; b = p->b; c = p->c; d = p->d;','a = p->a; b = p->b; c = p->c; d = p->d; e = p->e;'):
            L.append(gm(dict(c0,I=' '.join(p),V=v)))
print(len(L)); F.clear(); add(a,L); run(1300)
