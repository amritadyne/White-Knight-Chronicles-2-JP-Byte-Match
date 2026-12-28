import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
O=['-O2']; a='010143c8'; J=[]
A=lambda s:s.replace('_X','_'+a)
H='#include "wkc2.h"\nstruct En_X { u16 a, b; u16 gi() const { return b; } }; \nstruct Vt_X { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void rl(u16 k, void* w); };\nstruct Ls_X { En_X e[8]; u8 y; u8 n; }; struct Hd_X { u8 z[2]; u8 m_2; };\n'
for iv in ('const int inv = 0xffff;','const u16 inv = 0xffff;','u16 inv = 0xffff;','int inv = 65535;','volatile u16 inv = 0xffff;'):
 for lp in ('for (int i = 0; i < l->n; i++) { if (l->e[i].b != inv) v->rl(l->e[i].b, w); }','int i = 0; while (i < l->n) { if (l->e[i].b != inv) v->rl(l->e[i].b, w); i++; }','const En_X* e = l->e; for (int i = 0; i < l->n; i++, e++) { if (e->b != inv) v->rl(e->b, w); }','for (int i = 0; i < l->n; i++) { const En_X& e = l->e[i]; if (e.b != inv) v->rl(e.b, w); }','for (int i = 0; i < l->n; ++i) { const u16 k = l->e[i].b; if (k == inv) continue; v->rl(k, w); }'):
  for pre in (0,1):
   for t in ('l->n = 0; h->m_2 = 0;','h->m_2 = l->n = 0;'):
    J.append((A(H+'void f_X(Hd_X* h, Ls_X* l, Vt_X* v, void* w) { %s %s }\n'%((iv+' '+lp if pre else lp.replace('inv','0xffff')),t)),(iv,lp,pre,t)))
sy='_Z10f_%sP11Hd_%sP11Ls_%sP11Vt_%sPv'%((a,)*4)
R=run(a,sy,J,O); keep(a,sy,'u2',R,J); print([(r[0],J[r[2]][1]) for r in R][:8])
