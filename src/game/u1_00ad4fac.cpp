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
struct M_00ad4fac { u64 z[5]; };
struct Op_00ad4fac { Op_00ad4fac* nx; }; struct T_00ad4fac { u8 z[56]; M_00ad4fac m56; u8 z1[24]; M_00ad4fac m120; u8 z2[364]; volatile u32 fr; Op_00ad4fac* a; Op_00ad4fac* b; Op_00ad4fac* c; Op_00ad4fac* d; };
typedef void (*Fn)(void*, Op_00ad4fac*);
extern "C" bool fn_00c5f334(T_00ad4fac*); extern "C" bool fn_00c5eb70(Op_00ad4fac*); extern "C" void fn_00adfe40(M_00ad4fac*); extern "C" void fn_00adfd88(M_00ad4fac*);
typedef Op_00ad4fac* volatile VP;
static inline Op_00ad4fac* lp(VP* p) { Op_00ad4fac* o = *p; __asm__ volatile("isync" : : : "memory"); return o; }
static inline Op_00ad4fac* q1(VP* p, Op_00ad4fac* o, Op_00ad4fac* n) { return (Op_00ad4fac*)casr((volatile u32*)p, (u32)o, (u32)n); }
static inline Op_00ad4fac* q2(VP* p, Op_00ad4fac* o, Op_00ad4fac* n) { return (Op_00ad4fac*)casi((volatile u32*)p, (u32)o, (u32)n); }
static inline bool q3(VP* p, Op_00ad4fac* o, Op_00ad4fac* n) { return cas((volatile u32*)p, (u32)o, (u32)n); }
static inline bool q4(Op_00ad4fac* o, VP* p) { return cas((volatile u32*)p, (u32)o, 0); }
static inline Op_00ad4fac* q5(VP* p, Op_00ad4fac* o, Op_00ad4fac* n) { do { Op_00ad4fac* r = (Op_00ad4fac*)__lwarx((volatile u32*)p); if (r != o) return r; } while (!__stwcx((volatile u32*)p, (u32)n)); return o; }
static inline Op_00ad4fac* q6(VP* p, Op_00ad4fac* o, Op_00ad4fac* n) { Op_00ad4fac* r; do { r = (Op_00ad4fac*)__lwarx((volatile u32*)p); if (r != o) break; } while (!__stwcx((volatile u32*)p, (u32)n)); return r; }
static inline Op_00ad4fac* tk(volatile u32* p) { Op_00ad4fac* o; do { o = (Op_00ad4fac*)ld(p); } while (unlikely(!q3((VP*)p, o, 0))); return o; }
static inline void pb(volatile u32* p, Op_00ad4fac* l);
struct S_00ad4fac { volatile u32 v; };
static inline void app(Op_00ad4fac** q, Op_00ad4fac* l) { if (likely(l == 0)) return; while (*q) q = &(*q)->nx; *q = l; }
static inline void apq(Op_00ad4fac*& n, Op_00ad4fac*& l) { if (likely(l != 0)) { Op_00ad4fac** q = &n; while (*q) q = &(*q)->nx; *q = l; } l = n; }
static inline void pb(volatile u32* p, Op_00ad4fac* l) { while (!cas(p, 0, (u32)l)) { Op_00ad4fac* n = tk(p); if (likely(l != 0)) { Op_00ad4fac** q = &n; while (*q) q = &(*q)->nx; *q = l; } l = n; } }
static inline void pc(volatile u32* p, Op_00ad4fac* l) { if (likely(l != 0)) pb(p, l); }
static inline void ea(Op_00ad4fac* o, Fn f, void* c) { while (o) { fn_00c5eb70(o); f(c, o); o = o->nx; } }
void f_00ad4fac(T_00ad4fac* t, Fn fn, void* c) { if (unlikely(!fn_00c5f334(t))) return; fn_00adfe40(&t->m56); fn_00adfe40(&t->m120); volatile u32* p = &t->fr; Op_00ad4fac* l = tk(p); ea(l, fn, c); if (likely(l != 0)) pb(p, l); ea(t->a, fn, c); ea(t->b, fn, c); ea(t->c, fn, c); ea(t->d, fn, c); fn_00adfd88(&t->m120); fn_00adfd88(&t->m56); }
// as ._Z10f_00ad4facP10T_00ad4facPFvPvP11Op_00ad4facES1_ 00ad4fac
