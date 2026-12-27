import pv2
from pv2 import *
F.clear()
a='00aca6b4'
h=B[a][0]; h=h[:h.index('struct T; struct Op')]
h+='''struct T; struct Op; struct Ba { u32 z[38]; volatile u32 st; }; struct Op : Ba { T* t; u32 z2[4]; s64 v; };
struct Oq { u32 z[38]; volatile u32 st; T* t; u32 z2[4]; s64 v; };
extern "C" bool fn_00c5eb70(const void*); extern "C" void fn_00ad536c(T*, const void*);
extern "C" { static __attribute__((noinline)) int fn_00aca4e8(u32 a0, void* a1, s64 a2) { int r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2)); stub_any(); return r; } }
'''
for pt in ('Op','Ba','void','Oq'):
 for qt in ('Op','Ba','void','Oq'):
  for g1 in ('x','((Op*)x)','q','((Op*)q)'):       # st read
   for g2 in ('((Op*)x)','((Op*)q)','((Oq*)x)','((Oq*)q)'):  # v
    for g3 in ('((Op*)x)','((Op*)q)','((Oq*)q)'):
     for e in ('x','q'):
      for w in (0,1):
       if g1 in ('x','q') and {'x':pt,'q':qt}[g1]=='void': continue
       q='%s* q = (%s*)x;'%(qt,qt)
       p='if (unlikely(x == 0)) return 0x8001070a; fn_00c5eb70(x); '+q if w==0 else q+' if (unlikely(x == 0)) return 0x8001070a; fn_00c5eb70(x);'
       add(a,h+'int f(%s* x, s64* o) { %s int r = fn_00aca4e8(1, &q, 0); ld(&%s->st); if (o) *o = %s->v; fn_00ad536c(%s->t, %s); return r; }'%(pt,p,g1,g2,g3,e))
import random
L=F[a]; random.seed(1); random.shuffle(L); F.clear(); add(a,L[:1500])
run(900)
