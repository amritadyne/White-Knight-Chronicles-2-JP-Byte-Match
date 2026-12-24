import mt3; from mt3 import BO as B0
from mab import *
F.clear()
from mam import main
import sys
BO=[]
DD='struct Hd { u16 n; u8 z; u8 s; Hv e[1]; }; struct Cx { int x[2]; Cb c; }; struct D { Hd* h; u32 k; Cx* c; };\n'
LO=['if (!h->n) return; %s s = h->s; for (u32 i = 0; i < h->n; i++) up(t, c, &h->e[i], s, o);','%s s = h->s; for (u32 i = 0; i < h->n; i++) up(t, c, &h->e[i], s, o);','if (h->n) { %s s = h->s; u32 i = 0; do up(t, c, &h->e[i], s, o); while (++i < h->n); }']
for i in (133,81,34,232,0,1,2,33,99,100,166,199,265,298,331,364,397,430,463,496,82,83,132,134):
   b=B0[i]
   for ms in (0,1):
    up=b.replace('void f(','static inline void up(')
    if ms: up=up.replace('((s & 255) << 8)','(s << 8)')
    for lo in LO:
     for st in ('u32','u8'):
      BO.append(up+'\n'+DD+'struct X { int x[3]; u32 o; };\nvoid f(T* t, X* x, D* d) { Hd* h = d->h; Cb* c = &d->c->c; u32 o = x->o; %s }'%(lo%st))
C('00b425cc','P1TP1XP1D',*BO)
if __name__=='__main__': main()
