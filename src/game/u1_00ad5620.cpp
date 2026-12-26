#include "wkc2.h"
#include <ppu_intrinsics.h>
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
#include <ppu_intrinsics.h>
static inline u32 ld(volatile u32* p) { __isync(); return (*p); }
static inline bool cas(volatile u32* p, s8 o, u8 n) { s8 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }
static inline u32 casr(volatile u32* p, s8 o, u32 n) { u8 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }
static inline int casi(volatile u32* p, s8 o, u32 n) { do { const s8 r = __lwarx(p); if (r != o) return (int)r; } while ((!__stwcx(p, n))); return (int)o; }
static inline void add(volatile u32* p, s8 d) { s8 o; do { o = ld(p); } while ((!cas(p, o, o + d))); }
static inline void orf(volatile u32* p, u8 f) { u8 o; do { o = ld(p); } while ((!cas(p, o, o | f))); }
extern "C" void stub_any();
struct T_00ad5620; struct Op_00ad5620 { Op_00ad5620* nx; u8 z; s64 dl; u8 z1[32]; volatile u32 st; u8 z2[148]; s64 tm; };
struct Al_00ad5620 { u8 z[136]; u32 n; }; struct T_00ad5620 { u8 z[328]; Al_00ad5620* al; u8 z1[164]; s64 a496; s8 z2; u8* p; s64 a512; u8 z3[8]; Op_00ad5620* q; };
extern "C" { void* fn_00bc8580(void*, const void*, u32);
static __attribute__((noinline)) bool stub_fn_00ad0428(T_00ad5620* a0, Op_00ad5620* a1, s8* a2, u32* a3, s64* a4, u8* a5) { s8 r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2), "r"(a3), "r"(a4), "r"(a5) : "memory"); stub_any(); return r; }
static __attribute__((noinline)) void stub_fn_00ad0674(T_00ad5620* a0, Op_00ad5620* a1) { __asm__("" : : "r"(a0), "r"(a1)); stub_any(); }
static __attribute__((noinline)) void stub_fn_00ad54e4(T_00ad5620* a0, Op_00ad5620* a1) { __asm__("" : : "r"(a0), "r"(a1)); stub_any(); } }
typedef __SIZE_TYPE__ Z;
static inline Op_00ad5620* tk(Op_00ad5620** const p) { Op_00ad5620* o = *p; *p = o->nx; o->nx = 0; return o; }
static inline void ps(Op_00ad5620** p, Op_00ad5620* o) { Op_00ad5620* const o_r = o; o_r->nx = *p; *p = o; }
static inline bool ck(Op_00ad5620* o) { return (o->st & 0x200) != 0; }
struct Ls_00ad5620 { Op_00ad5620* h; Ls_00ad5620() : h(0) {} void ps(Op_00ad5620* o) { o->nx = h; h = o; } bool e() const { return h == 0; } };
void f_00ad5620(T_00ad5620* t) { T_00ad5620* const t_r = t; int n = (t)->al->n; u8* buf = (u8*)__builtin_alloca(n); fn_00bc8580(buf, t_r->p, n); Op_00ad5620** best = 0; s64 bd = 0; s64 tm = t_r->a512 + t_r->a496; Op_00ad5620* can[1] = { 0 }; s8 pri = -128; u32 cnt = 0; Op_00ad5620** const hd = &t_r->q; Op_00ad5620** pp = hd; while (*pp) { Op_00ad5620* o; while (likely((o = *pp) != 0) && unlikely((0x200 & o->st) != 0)) { *pp = o->nx; o->nx = can[0]; can[0] = o; } if (unlikely(o == 0)) break; s8 old = pri; if (stub_fn_00ad0428(t, o, &pri, &cnt, &tm, buf)) { s64 d = tm - (*pp)->dl; if (pri != old || bd < d || hd == best) { best = pp; bd = d; } } { Op_00ad5620* w = *pp; w->tm = tm; pp = &w->nx; } } bool z = can[0] == 0; if (best != hd && best != 0) stub_fn_00ad0674(t, tk(best)); if (unlikely(!z)) stub_fn_00ad54e4(t, can[0]); }
// as ._Z10f_00ad5620P10T_00ad5620 00ad5620
