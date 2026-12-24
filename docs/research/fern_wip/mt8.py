import mt3; from mt3 import BO as B0
from mab import *
F.clear()
from mam import main
BO=[];BP=[]
DD='struct Hd { u16 n; u8 z; u8 s; Hv e[1]; }; struct Cx { int x[2]; Cb c; }; struct D { Hd* h; u32 k; Cx* c; };\n'
LO=['%s if (n) { Hv* e = h->e; for (u32 i = 0; i < n; i++) up(t, c, e++, h->s, o); }','%s if (n == 0) return; Hv* e = h->e; u32 s = h->s; u32 i = 0; do { up(t, c, e, s, o); e++; i++; } while (i < n);','%s Hv* e = h->e; u32 s = h->s; for (u32 i = 0; i < n; i++, e++) up(t, c, e, s, o);','%s if (n) { Hv* e = h->e; u32 s = h->s; do { up(t, c, e++, s, o); } while (--n); }','%s Hv* e = h->e; u32 s = h->s; while (n--) up(t, c, e++, s, o);','%s if (n) { Hv* e = h->e; u32 s = h->s; u32 i = 0; do { up(t, c, e, s, o); e++; } while (++i < n); }','%s if (n) { u32 s = h->s; Hv* e = h->e; Hv* z = e + n; do { up(t, c, e, s, o); e++; } while (e < z); }','%s if (n) { u32 s = h->s; Hv* e = h->e; Hv* z = e + n; do { up(t, c, e, s, o); e++; } while (e != z); }','%s u32 s = h->s; Hv* e = h->e; Hv* z = e + n; while (e < z) { up(t, c, e, s, o); e++; }']
NN=['u16 n = h->n;','u32 n = h->n;','int n = h->n;']
for i in (133,81):
    b=B0[i]
    for ms in (0,1):
     up=b.replace('void f(','static inline void up(')
     if ms: up=up.replace('((s & 255) << 8)','(s << 8)')
     for lo in LO:
      for nn in NN:
       for it_ in ('u32 i','int i','u16 i'):
        if it_!='u32 i' and 'u32 i' not in lo: continue
        for cc in ('Hd* h = d->h; Cb* c = &d->c->c; %s OO',):
         X=((cc%nn)+lo.replace('%s','')).replace('u32 i',it_)
         BO.append(up+'\n'+DD+'struct X { int x[3]; u32 o; };\nvoid f(T* t, X* x, D* d) { %s }'%X.replace('OO','u32 o = x->o;'))
         BP.append('extern "C" u32 fn_00b3fde8(void*, u32, u32);\n'+up+'\n'+DD+'struct X { u16 x[3]; u16 o; };\nvoid f(T* t, X* x, D* d) { %s }'%X.replace('OO','').replace('Hd* h = d->h;','Hd* h = d->h; u32 o = fn_00b3fde8(d, d->k, x->o);'))
C('00b425cc','P1TP1XP1D',*BO); C('00b42474','P1TP1XP1D',*BP)
if __name__=='__main__': main()
