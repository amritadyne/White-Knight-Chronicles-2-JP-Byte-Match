import mt3; from mt3 import BO as B0
from mab import *
F.clear()
from mam import main
BO=[];BP=[]
DD='struct Hd { u16 n; u8 z; u8 s; Hv e[1]; }; struct Cx { int x[2]; Cb c; }; struct D { Hd* h; u32 k; Cx* c; };\n'
LO=['for (u32 i = 0; i < h->n; i++) up(t, c, &h->e[i], h->s, o);','u32 n = h->n; for (u32 i = 0; i < n; i++) up(t, c, &h->e[i], h->s, o);','u32 s = h->s; for (u32 i = 0; i < h->n; i++) up(t, c, &h->e[i], s, o);','for (u32 i = 0; i < h->n; i++) { Hv* e = &h->e[i]; up(t, c, e, h->s, o); }','Hv* e = h->e; for (u32 i = 0; i < h->n; i++, e++) up(t, c, e, h->s, o);','Hv* e = h->e; for (u32 i = 0; i < h->n; i++) up(t, c, e++, h->s, o);','Hv* e = h->e; for (u32 i = 0; i < h->n; i++) up(t, c, e + i, h->s, o);','Hv* e = h->e; u32 i = 0; while (i < h->n) { up(t, c, e, h->s, o); e++; i++; }','Hv* e = h->e; u32 s = h->s; for (int i = 0; i < h->n; i++, e++) up(t, c, e, s, o);']
for i in (133,81,34,232):
    b=B0[i]
    for ms in (0,1):
     up=b.replace('void f(','static inline void up(')
     if ms: up=up.replace('((s & 255) << 8)','(s << 8)')
     for lo in LO:
      for od in ('Hd* h = d->h; Cb* c = &d->c->c; u32 o = x->o; ','Hd* h = d->h; u32 o = x->o; Cb* c = &d->c->c; '):
         BO.append(up+'\n'+DD+'struct X { int x[3]; u32 o; };\nvoid f(T* t, X* x, D* d) { %s }'%(od+lo))
         BP.append('extern "C" u32 fn_00b3fde8(void*, u32, u32);\n'+up+'\n'+DD+'struct X { u16 x[3]; u16 o; };\nvoid f(T* t, X* x, D* d) { %s }'%(od.replace('u32 o = x->o;','').replace('Hd* h = d->h;','Hd* h = d->h; u32 o = fn_00b3fde8(d, d->k, x->o);')+lo))
C('00b425cc','P1TP1XP1D',*BO); C('00b42474','P1TP1XP1D',*BP)
if __name__=='__main__': main()
