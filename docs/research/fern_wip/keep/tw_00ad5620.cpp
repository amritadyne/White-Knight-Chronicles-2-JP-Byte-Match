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
extern "C" void stub_any();
struct T; struct Op { Op* nx; u32 z; s64 dl; u8 z1[32]; volatile u32 st; u8 z2[148]; s64 tm; };
struct Al { u8 z[136]; int n; }; struct T { u8 z[328]; Al* al; u8 z1[164]; s64 a496; u32 z2; u8* p; s64 a512; u8 z3[8]; Op* q; };
extern "C" { void* fn_00bc8580(void*, const void*, u32);
static __attribute__((noinline)) bool fn_00ad0428(T* a0, Op* a1, s8* a2, u32* a3, s64* a4, u8* a5) { u32 r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2), "r"(a3), "r"(a4), "r"(a5) : "memory"); stub_any(); return r; }
static __attribute__((noinline)) void fn_00ad0674(T* a0, Op* a1) { __asm__("" : : "r"(a0), "r"(a1)); stub_any(); }
static __attribute__((noinline)) void fn_00ad54e4(T* a0, Op* a1) { __asm__("" : : "r"(a0), "r"(a1)); stub_any(); } }
typedef __SIZE_TYPE__ Z;
static inline Op* tk(Op** p) { Op* o = *p; *p = o->nx; o->nx = 0; return o; }
static inline void ps(Op** p, Op* o) { o->nx = *p; *p = o; }
static inline bool ck(Op* o) { return (o->st & 0x200) != 0; }
struct Op_tw : Op {};
struct T_tw : T {};
struct T_tw_tw : T_tw {};
void f(T* t) { T_tw* t_q = (T_tw*)t; T_tw_tw* t_q_q = (T_tw_tw*)t_q; int n = t->al->n; u8* buf = (u8*)__builtin_alloca(n); fn_00bc8580(buf, t->p, n); s8 pri = -128; s64 tm = t_q->a512 + t->a496; u32 cnt = 0; Op** best = 0; s64 bd = 0; Op* can = 0; Op** const hd = &t->q; Op** pp = hd;
while (*pp) { Op* o; while (likely((o = *pp) != 0) && unlikely((o->st & 0x200) != 0)) { *pp = o->nx; o->nx = can; can = o; } if (o == 0) break; s8 old = pri; if (likely(fn_00ad0428(t, o, &pri, &cnt, &tm, buf))) { s64 d = tm - (*pp)->dl; if (pri != old) { best = pp; bd = d; } else if (bd < d || hd == best) { best = pp; bd = d; } } { Op* w = *pp; pp = &w->nx; w->tm = tm; } }
bool z = can == 0; if (best != hd && best != 0) fn_00ad0674(t, tk(best)); if (!likely(z)) fn_00ad54e4(t, can); }
