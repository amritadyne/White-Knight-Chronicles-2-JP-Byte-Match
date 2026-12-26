import pn9,pn8
from pn9 import *
pn8.B8=pn8.B8.replace('static inline u32 cz(','''template <class T> static inline T* t1(T* volatile* p, T* n) { T* r; do { r = (T*)__lwarx((volatile u32*)p); if (r != 0) break; } while (!__stwcx((volatile u32*)p, (u32)n)); return r; }
template <class T> static inline T* t2(T* volatile* p, T* n) { do { T* r = (T*)__lwarx((volatile u32*)p); if (r != 0) return r; } while (!__stwcx((volatile u32*)p, (u32)n)); return 0; }
template <class T> static inline T* t3(T* volatile* p, T* o, T* n) { T* r; do { r = (T*)__lwarx((volatile u32*)p); if (r != o) break; } while (!__stwcx((volatile u32*)p, (u32)n)); return r; }
template <class T> static inline T* t4(T* volatile* p, T* o, T* n) { do { T* r = (T*)__lwarx((volatile u32*)p); if (r != o) return r; } while (!__stwcx((volatile u32*)p, (u32)n)); return o; }
template <class T> static inline T* t5(T* volatile* p, T* o, T* n) { return (T*)casr((volatile u32*)p, (u32)o, (u32)n); }
template <class T> static inline T* t6(T* volatile* p, T* o, T* n) { return (T*)casi((volatile u32*)p, (u32)o, (u32)n); }
template <class T> static inline bool t7(T* volatile* p, T* n) { return cas((volatile u32*)p, 0, (u32)n); }
template <class T> static inline T* t8(T* volatile* p, T* n) { volatile u32* q = (volatile u32*)p; volatile u32* s = (volatile u32*)p; T* r; do { r = (T*)__lwarx(q); if (r != 0) break; } while (!__stwcx(s, (u32)n)); return r; }
template <class T> static inline T* t9(T* volatile* p, T* n) { int r; do { r = (int)__lwarx((volatile u32*)p); if (r != 0) break; } while (!__stwcx((volatile u32*)p, (u32)n)); return (T*)r; }
static inline u32 cz(''')
X=[]
for t in ('t1(&g.F, n) == 0','t2(&g.F, n) == 0','t3(&g.F, (Y*)0, n) == 0','t4(&g.F, (Y*)0, n) == 0','t5(&g.F, (Y*)0, n) == 0','t6(&g.F, (Y*)0, n) == 0','t7(&g.F, n)','t8(&g.F, n) == 0','t9(&g.F, n) == 0'):
    X+=['if (likely(%s)) continue; if (o) { DT(n); sg.al->v1(n, TG, 0, 0); }'%t,'if (unlikely(!(%s))) { if (o) { DT(n); sg.al->v1(n, TG, 0, 0); } }'%t]
o8['X']=X
def g11(c):
    s=g10(c)
    i=s.index('0x10340103'); return s[:i].replace('Y*','M*')+s[i:].replace('Y*','C*')
if __name__=='__main__': desc(a6,o8,g11,95)
