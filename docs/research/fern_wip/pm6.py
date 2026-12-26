import pm3
from pm3 import *
c0={k:v[0] for k,v in o4.items()}
F.clear(); L=[]
Hx='''typedef Op* volatile VP;
static inline Op* lp(VP* p) { Op* o = *p; __asm__ volatile("isync" : : : "memory"); return o; }
static inline Op* q1(VP* p, Op* o, Op* n) { return (Op*)casr((volatile u32*)p, (u32)o, (u32)n); }
static inline Op* q2(VP* p, Op* o, Op* n) { return (Op*)casi((volatile u32*)p, (u32)o, (u32)n); }
static inline bool q3(VP* p, Op* o, Op* n) { return cas((volatile u32*)p, (u32)o, (u32)n); }
static inline bool q4(Op* o, VP* p) { return cas((volatile u32*)p, (u32)o, 0); }
static inline Op* q5(VP* p, Op* o, Op* n) { do { Op* r = (Op*)__lwarx((volatile u32*)p); if (r != o) return r; } while (!__stwcx((volatile u32*)p, (u32)n)); return o; }
static inline Op* q6(VP* p, Op* o, Op* n) { Op* r; do { r = (Op*)__lwarx((volatile u32*)p); if (r != o) break; } while (!__stwcx((volatile u32*)p, (u32)n)); return r; }
'''
for ld_ in ('lp((VP*)p)','(Op*)ld(p)'):
  for q in ('q1','q2','q5','q6'):
    for c in ('%s((VP*)p, o, 0) != o'%q,'o != %s((VP*)p, o, 0)'%q,'!(%s((VP*)p, o, 0) == o)'%q): 
      L.append('Op* o; do { o = %s; } while (unlikely(%s)); return o;'%(ld_,c))
      L.append('for (;;) { Op* o = %s; if (likely(!(%s))) return o; }'%(ld_,c))
  for q in ('q3((VP*)p, o, 0)','q4(o, (VP*)p)'):
      L.append('Op* o; do { o = %s; } while (unlikely(!%s)); return o;'%(ld_,q)); L.append('Op* o; do { o = %s; } while (!likely(%s)); return o;'%(ld_,q))
L=[g4(dict(c0,T=t)).replace('static inline Op* tk(',Hx+'static inline Op* tk(',1) for t in L]
add(a,L)
if __name__=='__main__': run(1500)
