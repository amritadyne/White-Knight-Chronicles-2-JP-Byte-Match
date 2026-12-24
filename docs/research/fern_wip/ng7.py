import sys,os,itertools,re
import ng5,nb7; from ng5 import *
from nb7 import AS
F.clear()
from mam import main
G2='struct Cx; extern Cx* gc __asm__("lbl_015502b0");\nstruct Hp { char z[292]; }; struct Mg { char z[80]; Hp h1; Hp h2; char z2[2269-664]; bool b2269; }; extern Mg mg __asm__("lbl_01551208");\nextern "C" { void fn_00bce100(Cx*, AT); void fn_00bce230(Cx*, u32); void fn_00bce240(Cx*); void fn_00bce250(Cx*, u8, u32); void fn_00bcdf70(Cx*, u32, u32); void fn_00ae33f8(Cx*); void fn_00b8a050(void*, u32); void fn_00b898f4(void*); static __attribute__((noinline)) void fn_00b7c5fc(void* t) { __asm__("" : : "r"(t)); stub_any(); } }\n'
TT2='struct Wb { u32 first; }; struct Cb { Wb* p; u32 cur; inline void rs() { cur = p->first; } }; struct Db { Cb* p[2]; u32 i; NX };\nstruct T { char z[28]; u32 w28; char z1[8]; u32 w40; char z2[53-44]; bool b53; char z3[448-54]; Db a[2]; char z4[816-472]; Mx m; inline void go(); };\n'
P=[]
ASX='ASS("m_bDrawing", "d:/project", 1794)'
for nx in ('inline void nx() { i = (i + 1) & 1; p[i]->rs(); }',):
 for arg in ('(w40 & 1) ? 3 : 1','(-(w40 & 1) & 2) + 1','((-(w40 & 1) & 2) + 1) & 7','(w40 % 2) ? 3 : 1','(w40 & 1) == 0 ? 1 : 3','fl(w40)','fl2(w40 & 1)','fl3(w40 & 1)','1 + ((w40 & 1) ? 2 : 0)','(w40 & 1) ? (1 | 2) : 1','((w40 & 1) ? 2 : 0) | 1','(u8)((w40 & 1) ? 3 : 1)'):
  for at in ('u8','u32','Eb'):
   for ae in ('ASX; for (;;) {}',):
    for tail_ in ('a[0].nx(); a[1].nx(); b53 = false;',):
     for hh in ('fn_00b8a050(&mg.h1, 0); fn_00b898f4(&mg.h1); fn_00b8a050(&mg.h2, 0); fn_00b898f4(&mg.h2);','Hp* h = &mg.h1; fn_00b8a050(h, 0); fn_00b898f4(h); h = &mg.h2; fn_00b8a050(h, 0); fn_00b898f4(h);'):
      b='m.lk(); if (!b53) { %s } fn_00bce100(gc, %s); fn_00bce230(gc, 0); if (mg.b2269) { fn_00bce240(gc); fn_00bce250(gc, (u8)(w28 + 66), 1); } fn_00b7c5fc(this); w40++; fn_00bcdf70(gc, 68, w40); fn_00ae33f8(gc); %s %s m.ul();'%(ae.replace('ASX',ASX),arg,hh,tail_)
      P.append(SA+LX+AS+'struct Mx { u32 x[6]; inline void lk() { fn_0105af08(this, 0); } inline void ul() { fn_0105af28(this); } };\n'+G2.replace('AT',at).replace('struct Cx; e','enum Eb { b1 = 1, b2 = 4 }; struct Cx; e').replace('fn_00bce100(gc, ','fn_00bce100(gc, (%s)'%at)+'static inline u8 fl(u32 k) { u8 r = 1; if (k & 1) r |= 2; return r; }\nstatic inline u32 fl2(bool k) { return k ? 3 : 1; }\nenum Ek { E1 = 1, E3 = 3, E5 = 5 };\nstatic inline Ek fl3(bool k) { return k ? E3 : E1; }\n'+TT2.replace('NX',nx)+'inline void T::go() { %s }\nvoid f(T* t) { t->go(); }'%b.replace('fn_00bce100(gc, ','fn_00bce100(gc, (%s)('%at).replace('; fn_00bce230','); fn_00bce230',1).replace(')); fn_00bce230','))); fn_00bce230',1).replace('))); fn_00bce230',')); fn_00bce230',1))
C('00b7d904','P1T',*P)
if __name__=='__main__': main()
