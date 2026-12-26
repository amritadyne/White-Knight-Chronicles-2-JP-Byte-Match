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
extern "C" void stub_any();
struct T_00ad27d4; struct At_00ad27d4; struct V_00ad27d4 { u32 a, b, c; u64 d; u32 e; void set(const V_00ad27d4* p) { a = p->a; b = p->b; c = p->c; d = p->d; e = p->e; } bool eq(const V_00ad27d4& o) const { return a == o.a && b == o.b && c == o.c && d == o.d && e == o.e; } };
struct Nm_00ad27d4 { const char* s; u32 h; }; extern  V_00ad27d4 nv __asm__("lbl_0153d210");
struct Fh_00ad27d4 { u32 z[2]; T_00ad27d4* t; u32 z1; V_00ad27d4 v; Nm_00ad27d4 nm; u64 z2; s64 pos; s64 sz; u32 fl; int n; };
struct Op_00ad27d4 { u32 z[16]; u32 ty; u32 er; Nm_00ad27d4 nm; V_00ad27d4 v; u64 q[6]; Fh_00ad27d4* a160; u32 z3[11]; u32 st; };
extern "C" { bool fn_00c5f30c(Fh_00ad27d4*); static __attribute__((noinline)) Op_00ad27d4* stub_fn_00acf5e4(T_00ad27d4* a0, At_00ad27d4* a1) { Op_00ad27d4* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; }
static __attribute__((noinline)) Op_00ad27d4* stub_fn_00ad20bc(T_00ad27d4* a0, Op_00ad27d4* a1) { Op_00ad27d4* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; }
static __attribute__((noinline)) Op_00ad27d4* stub_fn_00ad2178(T_00ad27d4* a0, Op_00ad27d4* a1) { Op_00ad27d4* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; }
}
struct Op_tw_00ad27d4 : Op_00ad27d4 {}; struct Fh_tw_00ad27d4 : Fh_00ad27d4 {};
static inline Op_00ad27d4* fail(T_00ad27d4* t, Op_00ad27d4* o, u32 e) { o->er = e; return stub_fn_00ad20bc(t, o); }
static inline Op_00ad27d4* fai2(T_00ad27d4* t, Op_00ad27d4* o, Op_00ad27d4* p, u32 e) { p->er = e; return stub_fn_00ad20bc(t, o); }
static inline void cp(Nm_00ad27d4* d, const Nm_00ad27d4* n) { u32 s = (u32)n->s; u32 r = 0; if (*(const u8*)s != 0) r = s; d->s = (const char*)r; d->h = n->h; }
Op_00ad27d4* f_00ad27d4(T_00ad27d4* t, At_00ad27d4* at, Fh_00ad27d4* h) { Op_00ad27d4* o = stub_fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; Op_tw_00ad27d4* o2 = (Op_tw_00ad27d4*)o; Fh_tw_00ad27d4* h2 = (Fh_tw_00ad27d4*)h; if (unlikely(!fn_00c5f30c(h)) || unlikely(h->t != t)) return fail(t, o, 0x80010706); V_00ad27d4 v; v.set(&h->v); if (nv.eq(v) || !(h->fl & 2)) return fail(t, o, 0); o->ty = 12; o->st = 1; cp(&o2->nm, &h2->nm); o2->v.set(&v); o->a160 = h2; return stub_fn_00ad2178(t, o); }
// as ._Z10f_00ad27d4P10T_00ad27d4P11At_00ad27d4P11Fh_00ad27d4 00ad27d4
