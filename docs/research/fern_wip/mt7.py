import mt3; from mt3 import BO as B0
from mab import *
F.clear()
from mam import main
BO=[];BP=[]
DD='struct Hd { u16 n; u8 z; u8 s; Hv e[1]; }; struct Cx { int x[2]; Cb c; }; struct D { Hd* h; u32 k; Cx* c; };\n'
LO=['Hv* e = h->e; for (u32 i = 0; i < n; i++, e++) up(t, c, e, s, o);','Hv* e = h->e; if (n) { u32 i = 0; do { up(t, c, e, s, o); e++; i++; } while (i < n); }','if (n == 0) return; Hv* e = h->e; u32 i = 0; do { up(t, c, e, s, o); e++; i++; } while (i < n);','if (n) { Hv* e = h->e; u32 i = 0; do { up(t, c, e++, s, o); } while (++i < n); }','Hv* e = h->e; for (u32 i = 0; i != n; i++, e++) up(t, c, e, s, o);','if (n) { Hv* e = h->e; for (u32 i = 0; i < n; ++i) up(t, c, e++, s, o); }']
for i,b in enumerate(B0):
    if i not in (133,132,134,0,1,2,33,34,99,100,166,199,200,232,265,397): continue
    up=b.replace('void f(','static inline void up(')
    for lo in LO:
     for nn in ('u32 n = h->n; u32 s = h->s;','u32 s = h->s; u32 n = h->n;'):
      for cc in ('Cb* c = &d->c->c; %s ','%s Cb* c = &d->c->c; ',):
       X=(cc%nn)+lo
       BO.append(up+'\n'+DD+'struct X { int x[3]; u32 o; };\nvoid f(T* t, X* x, D* d) { Hd* h = d->h; u32 o = x->o; %s }'%X)
       BP.append('extern "C" u32 fn_00b3fde8(void*, u32, u32);\n'+up+'\n'+DD+'struct X { u16 x[3]; u16 o; };\nvoid f(T* t, X* x, D* d) { Hd* h = d->h; u32 o = fn_00b3fde8(d, d->k, x->o); %s }'%X)
C('00b425cc','P1TP1XP1D',*BO); C('00b42474','P1TP1XP1D',*BP)
if __name__=='__main__': main()
