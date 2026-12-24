import sys,os,itertools,re
import ng7; from ng7 import *
F.clear()
from mam import main
T3='struct Wb { u32 first; }; struct Cb { Wb* p; u32 cur; inline void rs() { cur = p->first; } };\nstruct T { char z[28]; u32 w28; char z1[8]; u32 w40; char z2[53-44]; bool b53, b54; char z3[448-55]; Cb* pa[2]; u32 ia; Cb* pb[2]; u32 ib; char z4[816-472]; Mx m; inline void go(); };\n'
P=[]
MXX='struct Mx { u32 x[6]; inline void lk() { fn_0105af08(this, 0); } inline void ul() { fn_0105af28(this); } };\n'
for nx in ('ia = (ia + 1) & 1; pa[ia]->rs(); ib = (ib + 1) & 1; pb[ib]->rs();','ia = (ia + 1) & 1; Cb* x = pa[ia]; x->rs(); ib = (ib + 1) & 1; Cb* y = pb[ib]; y->rs();','ia++; ia &= 1; pa[ia]->rs(); ib++; ib &= 1; pb[ib]->rs();'):
  for tl in ('N b53 = false;','b53 = false; N'):
    for hh in ('fn_00b8a050(&mg.h1, 0); fn_00b898f4(&mg.h1); fn_00b8a050(&mg.h2, 0); fn_00b898f4(&mg.h2);','Hp* h = &mg.h1; fn_00b8a050(h, 0); fn_00b898f4(h); h = &mg.h2; fn_00b8a050(h, 0); fn_00b898f4(h);','rh(&mg.h1); rh(&mg.h2);'):
     for th in (0,1,2):
      b='m.lk(); if (!b53) { %s; for (;;) {} } fn_00bce100(gc, (w40 & 1) == 0 ? 1 : 3); fn_00bce230(gc, 0); if (mg.b2269) { fn_00bce240(gc); fn_00bce250(gc, (u8)(w28 + 66), 1); } fn_00b7c5fc(this); w40++; fn_00bcdf70(gc, 68, w40); fn_00ae33f8(gc); %s %s m.ul();'%(ASX,hh,tl.replace('N',nx))
      s=SA+LX+AS+MXX+G2.replace('AT','u8')+'static inline void rh(Hp* h) { fn_00b8a050(h, 0); fn_00b898f4(h); }\n'+T3+'inline void T::go() { %s }\nvoid f(T* t) { t->go(); }'%b
      if th==1:
        s=s.replace('inline void go(); };','void f(); };').replace('inline void T::go()','void T::f()').replace('\nvoid f(T* t) { t->go(); }','')
      if th==2:
        i=s.index('inline void T::go() {'); c=s[i+len('inline void T::go() {'):s.index('\nvoid f(T* t)')]
        c=re.sub(r'\b(m|b53|w40|w28|ia|ib|pa|pb)\b(?!\")',lambda q:'t->'+q.group(1),c).replace('this','t').replace('"t->','"').replace("t->m_b","m_b")
        s=s[:i]+'void f(T* t) {'+c
      P.append((th,s))
C('00b7d904','P1T',*[s for t,s in P if t!=1]);
F.setdefault('00b7d904',[])
for t,s in P:
  if t==1: C('00b7d904','X',s); F['00b7d904'][-1]=(F['00b7d904'][-1][0],re.sub(r'// as \S+','// as ._ZN1T1fEv',F['00b7d904'][-1][1]))
if __name__=='__main__': main()
