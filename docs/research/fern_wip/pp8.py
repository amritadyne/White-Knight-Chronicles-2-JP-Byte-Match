import pp4
from pp4 import *
c0={k:v[0] for k,v in o1.items()}
E1='e = p->e; a = p->a; b = p->b; c = p->c; d = p->d;'; A1='a = p->a; b = p->b; c = p->c; d = p->d; e = p->e;'
L=[]
for V_ in (E1,A1):
  for I in ('h->sz = 0; h->z2 = 0; h->pos = 0; h->v.set(&nv); h->n = 0; h->fl = fl; h->t = t;','h->sz = 0; h->z2 = 0; h->pos = 0; h->v.set(&nv); h->fl = fl; h->n = 0; h->t = t;','h->v.set(&nv); h->sz = 0; h->z2 = 0; h->pos = 0; h->n = 0; h->fl = fl; h->t = t;','h->t = t; h->fl = fl; h->v.set(&nv); h->z2 = 0; h->pos = 0; h->sz = 0; h->n = 0;','h->t = t; h->fl = fl; h->v.set(&nv); h->sz = 0; h->z2 = 0; h->pos = 0; h->n = 0;'):
    L.append(gm(dict(c0,I=I,V=V_)))
r,O=bat.score(a,[x+'\n// as ._Z1f 0' for x in L]); print(r)
def seg(o): 
    i=[k for k,x in enumerate(o) if 'li r23,1' in x][0]; return '; '.join(o[i+2:i+30])
print(seg(bat.target(a)))
for i in range(len(L)): print(r[i],seg(O[i]))
