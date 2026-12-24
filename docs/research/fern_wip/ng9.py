import sys,os,itertools,re
import ng8; from ng8 import *
Z=[body(s) for l,s in F['00b7d904']]
F.clear()
from mam import main
z=Z[0]; i=z.index('fn_00ae33f8(gc); ')+len('fn_00ae33f8(gc); '); j=z.index('ia = (ia + 1)')
P=[]
hh=['mg.fl();','mg.fl2();','{ Mg* q = &mg; fn_00b8a050(&q->h1, 0); fn_00b898f4(&q->h1); fn_00b8a050(&q->h2, 0); fn_00b898f4(&q->h2); }','mg.h1.fl(); mg.h2.fl();','{ Hp& a = mg.h1; a.fl(); } { Hp& a = mg.h2; a.fl(); }','h1().fl(); h2().fl();','mg.g1()->fl(); mg.g2()->fl();','fn_00b8a050((void*)(u32)&mg.h1, 0); fn_00b898f4((void*)(u32)&mg.h1); fn_00b8a050((void*)(u32)&mg.h2, 0); fn_00b898f4((void*)(u32)&mg.h2);']
decl=[0,1,2]
for h in hh:
 for ex in ('extern Mg mg','Mg mg'):
  for w in ('w40++; fn_00bcdf70(gc, 68, w40);','fn_00bcdf70(gc, 68, ++w40);','{ u32 k = w40 + 1; w40 = k; fn_00bcdf70(gc, 68, k); }','{ Cx* c = gc; w40++; fn_00bcdf70(c, 68, w40); }'):
   for u in (0,1,2):
    t=z[:i]+h+' '+z[j:]
    t=t.replace('w40++; fn_00bcdf70(gc, 68, w40);',w).replace('extern Mg mg',ex)
    t=t.replace('struct Hp { char z[292]; };','extern "C" { void fn_00b8a050(void*, u32); void fn_00b898f4(void*); }\nstruct Hp { char z[292]; inline void a() { fn_00b8a050(this, 0); } inline void b() { fn_00b898f4(this); } inline void fl() { fn_00b8a050(this, 0); fn_00b898f4(this); } };')
    t=t.replace('bool b2269; };','bool b2269; inline Hp* g1() { return &h1; } inline Hp* g2() { return &h2; } inline void fl() { h1.fl(); h2.fl(); } inline void fl2() { fn_00b8a050(&h1, 0); fn_00b898f4(&h1); fn_00b8a050(&h2, 0); fn_00b898f4(&h2); } };')
    t=t.replace('static inline void rh(','static inline Hp& h1() { return mg.h1; }\nstatic inline Hp& h2() { return mg.h2; }\nstatic inline void rh(')
    if u==1: t=t.replace('void fn_00ae33f8(Cx*)','u32 fn_00ae33f8(Cx*)').replace('void fn_00b898f4(void*)','int fn_00b898f4(void*)')
    if u==2: t=t.replace('Cx* gc','Cx* volatile gc')
    P.append(t)
C('00b7d904','P1T',*P)
if __name__=='__main__': main()
