extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
#include <ppu_intrinsics.h>
static inline u32 ld(volatile u32* p) { u32 v = *p; __isync(); return v; }
static inline bool cas(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }
static inline u32 casr(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }
static inline int casi(volatile u32* p, u32 o, u32 n) { do { u32 r = __lwarx(p); if (r != o) return (int)r; } while (!__stwcx(p, n)); return (int)o; }
static inline void add(volatile u32* p, int d) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o + d))); }
static inline void orf(volatile u32* p, u32 f) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o | f))); }
struct M { u64 z[5]; };
struct Op { Op* nx; }; struct T { u8 z[56]; M m56; u8 z1[24]; M m120; u8 z2[364]; volatile u32 fr; Op* a; Op* b; Op* c; Op* d; };
typedef void (*Fn)(void*, Op*);
extern "C" bool fn_00c5f334(T*); extern "C" bool fn_00c5eb70(Op*); extern "C" void fn_00adfe40(M*); extern "C" void fn_00adfd88(M*);
typedef Op* volatile VP;
static inline Op* lp(VP* p) { Op* o = *p; __asm__ volatile("isync" : : : "memory"); return o; }
static inline Op* q1(VP* p, Op* o, Op* n) { return (Op*)casr((volatile u32*)p, (u32)o, (u32)n); }
static inline Op* q2(VP* p, Op* o, Op* n) { return (Op*)casi((volatile u32*)p, (u32)o, (u32)n); }
static inline bool q3(VP* p, Op* o, Op* n) { return cas((volatile u32*)p, (u32)o, (u32)n); }
static inline bool q4(Op* o, VP* p) { return cas((volatile u32*)p, (u32)o, 0); }
static inline Op* q5(VP* p, Op* o, Op* n) { do { Op* r = (Op*)__lwarx((volatile u32*)p); if (r != o) return r; } while (!__stwcx((volatile u32*)p, (u32)n)); return o; }
static inline Op* q6(VP* p, Op* o, Op* n) { Op* r; do { r = (Op*)__lwarx((volatile u32*)p); if (r != o) break; } while (!__stwcx((volatile u32*)p, (u32)n)); return r; }
static inline Op* tk(volatile u32* p) { Op* o; do { o = (Op*)ld(p); } while (unlikely(!q3((VP*)p, o, 0))); return o; }
static inline void pb(volatile u32* p, Op* l);
struct S { volatile u32 v; };
static inline void app(Op** q, Op* l) { if (likely(l == 0)) return; while (*q) q = &(*q)->nx; *q = l; }
static inline void apq(Op*& n, Op*& l) { if (likely(l != 0)) { Op** q = &n; while (*q) q = &(*q)->nx; *q = l; } l = n; }
static inline void pb(volatile u32* p, Op* l) { while (!cas(p, 0, (u32)l)) { Op* n = tk(p); if (likely(l != 0)) { Op** q = &n; while (*q) q = &(*q)->nx; *q = l; } l = n; } }
static inline void pc(volatile u32* p, Op* l) { if (likely(l != 0)) pb(p, l); }
static inline void ea(Op* o, Fn f, void* c) { while (o) { fn_00c5eb70(o); f(c, o); o = o->nx; } }
void f(T* t, Fn fn, void* c) { if (unlikely(!fn_00c5f334(t))) return; fn_00adfe40(&t->m56); fn_00adfe40(&t->m120); volatile u32* p = &t->fr; Op* l = tk(p); ea(l, fn, c); if (likely(l != 0)) pb(p, l); ea(t->a, fn, c); ea(t->b, fn, c); ea(t->c, fn, c); ea(t->d, fn, c); fn_00adfd88(&t->m120); fn_00adfd88(&t->m56); }
// as ._Z1fP1TPFvPvP2OpES1_ 00ad4fac
