import sys,os,itertools,re
import ng9; from ng9 import *
Z9=[body(s) for l,s in F['00b7d904']]
F.clear()
from mam import main
z=Z9[12]
P=[]
fl=['mg.fl();','fr();','{ Hp* h = &mg.h1; h->fl(); } { Hp* h = &mg.h2; h->fl(); }','frh(mg);']
for f_ in fl:
 for a in ('fn_00ae33f8(gc);','{ fli(gc); }','{ Cx* c = gc; fn_00ae33f8(c); }'):
  for w in ('w40++; fn_00bcdf70(gc, 68, w40);','ww(gc);','w40 = w40 + 1; { u32 k = w40; fn_00bcdf70(gc, 68, k); }','wx(gc, 68, ++w40);'):
   for c5 in ('fn_00b7c5fc(this);','cc();','{ T* t = this; fn_00b7c5fc(t); }'):
    for br in ('if (mg.b2269) {','if (mg.isb()) {','{ Mg& q = mg; if (!q.b2269) goto n; '):
     t=z.replace('mg.fl();',f_).replace('fn_00ae33f8(gc);',a).replace('w40++; fn_00bcdf70(gc, 68, w40);',w).replace('fn_00b7c5fc(this);',c5)
     k=t.index('fn_00bce230(gc, 0);'); t=t[:k]+t[k:].replace('if (mg.b2269) {',br,1)
     if 'goto n' in br: t=t.replace('(u8)(w28 + 66), 1); }','(u8)(w28 + 66), 1); } n:')
     t=t.replace('inline void go(); };','inline void go(); inline void ww(Cx* c) { w40++; fn_00bcdf70(c, 68, w40); } inline void cc() { fn_00b7c5fc(this); } };').replace('inline void fl() { h1.fl','inline bool isb() const { return b2269; } inline void fl() { h1.fl')
     t=t.replace('static inline void rh(','static inline void fr() { mg.h1.fl(); mg.h2.fl(); }\nstatic inline void frh(Mg& q) { q.h1.fl(); q.h2.fl(); }\nstatic inline void fli(Cx* c) { fn_00ae33f8(c); }\nstatic inline void wx(Cx* c, u32 a, u32 b) { fn_00bcdf70(c, a, b); }\nstatic inline void rh(',1)
     P.append(t)
C('00b7d904','P1T',*P)
if __name__=='__main__': main()
