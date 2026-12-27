import pu2
from pu2 import *
o1['X']=['!c']
K1='if (o->st == 10) { Fh* h = o->a160; if (h) { o->st = 11; o->r.ty = 13; cp(&o->nm, &h->nm); o->v.set(&h->v); } }'
K2=K1.replace('o->st = 11; o->r.ty = 13;','o->r.ty = 13; o->st = 11;')
K3='if (o->st == 10 && o->a160) { Fh* h = o->a160; o->st = 11; o->r.ty = 13; cp(&o->nm, &h->nm); o->v.set(&h->v); }'
o1['K']=['if (unlikely(c)) { %s if (o->st == 11) c = false; }'%k for k in (K1,K2,K3)]+['if (unlikely(c)) { tr(o); if (o->st == 11) c = false; }']
o1['N']=[o1['N'][0]+'static inline void tr(Op* o) { '+K1+' }\n']
o1['H']+=['if (likely(o != 0)) { o->nx = t->act; t->act = o; }','Op* q = o; if (likely(q != 0)) { q->nx = t->act; t->act = q; }','ph(t, o);']
o1['N']=[o1['N'][0]+'static inline void ph(T* t, Op* o) { if (likely(o != 0)) { o->nx = t->act; t->act = o; } }\nstatic inline bool i2(Rs* r) { return isf(&r->ty); }\nstatic inline bool i3(const Op* o) { return isf(&o->r.ty) && o->a128 == 0; }\n']
o1['Z']=[x.replace('isz(o)',y) for x in o1['Z'][:3] for y in ('isz(o)','isf(&o->r.ty) && o->a128 == 0','isf(&e->ty->ty) && o->a128 == 0')]
if __name__=='__main__': desc(a,o1,g2,100)
