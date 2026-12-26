import pm3
from pm3 import *
c0={k:v[0] for k,v in o4.items()}
T3=o4['T'][3]; print(T3)
Ts=['Op* o; Op* r; do { o = (Op*)ld(p); r = (Op*)casi(p, (u32)o, 0); } while (unlikely(o != r)); return o;','Op* r; Op* o; do { o = (Op*)ld(p); r = (Op*)casi(p, (u32)o, 0); } while (unlikely(o != r)); return o;','Op* o; do { o = (Op*)ld(p); } while (unlikely(o != (Op*)casi(p, (u32)o, 0))); return o;','Op* o; do { o = (Op*)ld(p); } while (unlikely(!eq(o, (Op*)casi(p, (u32)o, 0)))); return o;','Op* o; do { o = (Op*)ld(p); } while (unlikely(!cx(p, o, 0))); return o;','Op* o; for (;;) { o = (Op*)ld(p); Op* r = (Op*)casi(p, (u32)o, 0); if (likely(r == o)) break; } return o;','Op* o; for (;;) { o = (Op*)ld(p); Op* r = (Op*)casi(p, (u32)o, 0); if (likely(o == r)) return o; }','Op* o; do { o = (Op*)ld(p); } while (unlikely(!cy(p, o, 0))); return o;','u32 r; u32 o; do { o = ld(p); r = (u32)casi(p, o, 0); } while (unlikely(o != r)); return (Op*)o;','int o; do { o = (int)ld(p); } while (unlikely(o != casi(p, o, 0))); return (Op*)o;']
F.clear()
for t in Ts+[T3]:
    x=g4(dict(c0,T=t)).replace('struct S {','static inline bool eq(Op* x, Op* y) { return x == y; }\nstatic inline bool cx(volatile u32* p, Op* o, Op* n) { Op* r = (Op*)casi(p, (u32)o, (u32)n); return o == r; }\nstatic inline Op* cz(volatile u32* p, Op* o, Op* n) { do { Op* r = (Op*)__lwarx(p); if (o != r) return r; } while (!__stwcx(p, (u32)n)); return o; }\nstatic inline bool cy(volatile u32* p, Op* o, Op* n) { return cz(p, o, n) == o; }\nstruct S {',1)
    F.setdefault(a,[]).append(x); F[a].append(x.replace('(int)r; } while (!__stwcx(p, n)); return (int)o;','(int)r; } while (!__stwcx(p, n)); int q = (int)o; return q;'))
    F[a].append(x.replace('u32 r = __lwarx(p); if (r != o) return (int)r;','u32 r = __lwarx(p); if (o != r) return (int)r;'))
if __name__=='__main__': run(1500)
