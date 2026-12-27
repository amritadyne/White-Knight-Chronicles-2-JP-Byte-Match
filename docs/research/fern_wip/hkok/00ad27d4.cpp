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
struct T; struct At; struct V { u32 a, b, c; u64 d; u32 e; void set(const V* p) { a = p->a; b = p->b; c = p->c; d = p->d; e = p->e; } bool eq(const V& o) const { return a == o.a && b == o.b && c == o.c && d == o.d && e == o.e; } };
struct Nm { const char* s; u32 h; }; extern  V nv __asm__("lbl_0153d210");
struct Fh { u32 z[2]; T* t; u32 z1; V v; Nm nm; u64 z2; s64 pos; s64 sz; u32 fl; int n; };
struct Op { u32 z[16]; u32 ty; u32 er; Nm nm; V v; u64 q[6]; Fh* a160; u32 z3[11]; u32 st; };
extern "C" { bool fn_00c5f30c(Fh*); static __attribute__((noinline)) Op* fn_00acf5e4(T* a0, At* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; }
static __attribute__((noinline)) Op* fn_00ad20bc(T* a0, Op* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; }
static __attribute__((noinline)) Op* fn_00ad2178(T* a0, Op* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; }
}
struct Op_tw : Op {}; struct Fh_tw : Fh {};
static inline Op* fail(T* t, Op* o, u32 e) { o->er = e; return fn_00ad20bc(t, o); }
static inline Op* fai2(T* t, Op* o, Op* p, u32 e) { p->er = e; return fn_00ad20bc(t, o); }
static inline void cp(Nm* d, const Nm* n) { u32 s = (u32)n->s; u32 r = 0; if (*(const u8*)s != 0) r = s; d->s = (const char*)r; d->h = n->h; }
Op* f(T* t, At* at, Fh* h) { Op* o = fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; Op_tw* o2 = (Op_tw*)o; Fh_tw* h2 = (Fh_tw*)h; if (unlikely(!fn_00c5f30c(h)) || unlikely(h->t != t)) return fail(t, o, 0x80010706); V v; v.set(&h->v); if (nv.eq(v) || !(h->fl & 2)) return fail(t, o, 0); o->ty = 12; o->st = 1; cp(&o2->nm, &h2->nm); o2->v.set(&v); o->a160 = h2; return fn_00ad2178(t, o); }
// as ._Z1fP1TP2AtP2Fh 00ad27d4
