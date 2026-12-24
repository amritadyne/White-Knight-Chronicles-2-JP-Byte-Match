import mt3; from mt3 import BO as B0
from mt1 import CB
from mab import *
F.clear()
from mam import main
BO=[];BP=[]
DD='struct Hd { u16 n; u8 z; u8 s; Hv e[1]; }; struct Cx { int x[2]; Cb c; }; struct D { Hd* h; int k; Cx* c; };\n'
import re
for i,b in enumerate(B0):
    if i%3==0 and i%2: continue
    up=b.replace('void f(','static inline void up(')
    for lo in ('for (u32 i = 0; i < n; i++) up(t, c, &h->e[i], s, o);','Hv* e = h->e; for (u32 i = 0; i < n; i++) up(t, c, &e[i], s, o);'):
      BO.append(up+'\n'+DD+'struct X { int x[3]; u32 o; };\nvoid f(T* t, X* x, D* d) { Hd* h = d->h; Cb* c = &d->c->c; u32 o = x->o; u32 n = h->n; u32 s = h->s; %s }'%lo)
      BP.append('extern "C" u32 fn_00b3fde8(void*, int, int);\n'+up+'\n'+DD+'struct X { u16 x[3]; u16 o; };\nvoid f(T* t, X* x, D* d) { Hd* h = d->h; u32 o = fn_00b3fde8(d, d->k, x->o); Cb* c = &d->c->c; u32 n = h->n; u32 s = h->s; %s }'%lo)
C('00b425cc','P1TP1XP1D',*BO[::3]+BO[2*133-88:2*133-80]); C('00b42474','P1TP1XP1D',*BP[::4])
if __name__=='__main__': main()
