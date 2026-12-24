import mt3; from mt3 import BO as B0
import mt9
from mab import *
F.clear()
from mam import main
BO=[]
DD='struct Hd { u16 n; u8 z; %s s; Hv e[1]; }; struct Cx { int x[2]; Cb c; }; struct D { Hd* h; u32 k; Cx* c; };\n'
for i,b in enumerate(B0):
   up=b.replace('void f(','static inline void up(').replace('((s & 255) << 8)','(s << 8)')
   for lo in ('for (u32 i = 0; i < h->n; i++) up(t, c, &h->e[i], h->s, o);',):
      for od in ('Hd* h = d->h; Cb* c = &d->c->c; u32 o = x->o; ',):
         BO.append(up+'\n'+DD%'u8'+'struct X { int x[3]; u32 o; };\nvoid f(T* t, X* x, D* d) { %s }'%(od+lo))
C('00b425cc','P1TP1XP1D',*BO)
if __name__=='__main__': main()
