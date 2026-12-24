import mp3
from mab import *
O={k:list(v) for k,v in F.items()}; F.clear()
from mam import main
for a in ('00b3b0cc','00b3b1ec'): F[a]=[x for x in O[a] if 'noinline' in x[1]]
P=[]
for k,s in mp3.O['00b3903c']:
 for b in ('u32 v = (1 << t->n) - 1; t->m.lock(); if ((t->mask & v) != v) { Cv* c = &t->c; do c->wt(); while ((t->mask & v) != v); } t->m.unlock();','u32 v = (1 << t->n) - 1; t->m.lock(); Cv& c = t->c; while ((t->mask & v) != v) c.wt(); t->m.unlock();','u32 v = (1 << t->n) - 1; Mx& m = t->m; m.lock(); while (v != (t->mask & v)) t->c.wt(); m.unlock();','u32 v = (1 << t->n) - 1; t->m.lock(); t->w(v); t->m.unlock();'):
  j=s.index('void f('); P.append(s[:j].replace('u32 mask;','u32 mask; void w(u32 v) { while ((mask & v) != v) c.wt(); }')+'void f(W* t) { %s }'%b)
C('00b3903c','P1W',*P)
if __name__=='__main__': main()
