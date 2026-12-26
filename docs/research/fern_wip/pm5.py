import pm3
from pm3 import *
c0={k:v[0] for k,v in o4.items()}
H_='''static inline int c1(u32 o, volatile u32* p, u32 n) { u32 r; do { r = __lwarx(p); if (@K) return (int)r; } while (!__stwcx(p, n)); return (int)o; }
static inline int c2(volatile u32* p, u32 n, u32 o) { u32 r; do { r = __lwarx(p); if (@K) return (int)r; } while (!__stwcx(p, n)); return (int)o; }
static inline int c3(int o, volatile u32* p, u32 n) { int r; do { r = (int)__lwarx(p); if (@K) return r; } while (!__stwcx(p, n)); return o; }
static inline int c4(u32 n, u32 o, volatile u32* p) { u32 r; do { r = __lwarx(p); if (@K) return (int)r; } while (!__stwcx(p, n)); return (int)o; }
static inline u32 c5(u32 o, volatile u32* p, u32 n) { u32 r; do { r = __lwarx(p); if (@K) return r; } while (!__stwcx(p, n)); return o; }
'''
F.clear(); L=[]
for K in ('o != r','r != o'):
  for C in ('c1(o, p, 0)','c2(p, 0, o)','c3(o, p, 0)','c4(0, o, p)','c5(o, p, 0)'):
    for t in ('u32 o; do { o = ld(p); } while (unlikely((u32)C != o)); return (Op*)o;','u32 o; do { o = ld(p); } while (unlikely(o != (u32)C)); return (Op*)o;','int o; do { o = ld(p); } while (unlikely((int)C != o)); return (Op*)o;','int o; do { o = ld(p); } while (unlikely(o != (int)C)); return (Op*)o;','u32 o; for (;;) { o = ld(p); if (likely((u32)C == o)) break; } return (Op*)o;','u32 o; do { o = ld(p); } while (!likely((u32)C == o)); return (Op*)o;'):
        L.append(g4(dict(c0,T=t.replace('C',C))).replace('static inline Op* tk(',H_.replace('@K',K)+'static inline Op* tk(',1))
add(a,L)
if __name__=='__main__': run(1500)
