#include "wkc2.h"
#include <ppu_intrinsics.h>
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
#include <ppu_intrinsics.h>
static inline u32 ld(volatile u32* p) { __isync(); return (*p); }
static inline bool cas(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }
static inline u32 casr(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }
static inline int casi(volatile u32* p, u32 o, u32 n) { do { u32 r = __lwarx(p); if (r != o) return (int)r; } while (!__stwcx(p, n)); return (int)o; }
static inline void add(volatile u32* p, int d) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o + d))); }
static inline void orf(volatile u32* p, u32 f) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o | f))); }
extern "C" void stub_any();
struct M { u64 z[5]; }; struct T { u8 z[288]; M m; }; struct At { u32 z[5]; int fl; }; struct V { void* a; u32 b, c; u64 d; u32 e; V() {} void set(const V* p) {a = p->a; b = p->b; d = p->d; c = p->c; e = p->e;} void se2(const V* p) {a = p->a; b = p->b; c = p->c; d = p->d; e = p->e;} V(const V& o) { const V* p = &o; a = p->a; b = p->b; c = p->c; d = p->d; e = p->e; } V& operator=(const V& o) { const V* p = &o; a = p->a; b = p->b; d = p->d; c = p->c; e = p->e; return *this; } bool eq(const V& o) const { return a == o.a && b == o.b && c == o.c && d == o.d && e == o.e; } };
struct Nm { const char* s; u32 h; }; extern  V nv __asm__("lbl_0153d210");
struct V2 { u32 a, b, c; u64 d; u32 e; }; struct Fh { u32 z[2]; T* t; u32 z1; V v; Nm nm; u64 z2; s64 pos; s64 sz; u32 fl; int n; };
struct Op { u32 z[7]; u32 fl; u32 z7[8]; u32 ty; u32 er; Nm nm; V v; s64 a112, a120, a128, a136; void* a144; u32 z4[3]; Fh* a160; u32 z5; s64 a168, a176, a184; void* a192; u32 z6[3]; u32 st; };
extern "C" { bool fn_00c5f30c(Fh*); void fn_00adfe40(M*); void fn_00adfd88(M*); static __attribute__((noinline)) Op* fn_00acf5e4(T* a0, At* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; }
static __attribute__((noinline)) Op* fn_00ad20bc(T* a0, Op* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; }
static __attribute__((noinline)) Op* fn_00ad2178(T* a0, Op* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; }
}
struct Op_tw : Op {}; struct Fh_tw : Fh {};
struct T_tw : T {};
static inline Op* fail(T* t, Op* o, u32 e) { o->er = e; return fn_00ad20bc(t, o); }
static inline Op* fai2(T* t, Op* o, Op* p, u32 e) { p->er = e; return fn_00ad20bc(t, o); }
static inline void cp(Nm* d, const Nm* n) {u32 s = (u32)n->s; u32 r = 0; if (*(const u8*)s != 0) r = s; d->s = (const char*)r; d->h = n->h;}
static inline const s64& mn(const s64& a, const s64& b) { if (b < a) return b; return a; }
static inline const s64& mx(const s64& a, const s64& b) { if (a < b) return b; return a; }
struct Lk { M* m; Lk(M* a) : m(a) { fn_00adfe40(m); } ~Lk() { fn_00adfd88(m); } };
Op* f(T* t, At* at, Fh* h, void* d, s64 n, s64 off) { Op* o = fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; Op_tw* o2 = (Op_tw*)o; Fh_tw* h2 = (Fh_tw*)h; o->a144 = d; o->a192 = d; o->a128 = n; o->a168 = n; o->a112 = off; o->a184 = off; if (unlikely(!fn_00c5f30c(h)) || unlikely(h->t != t)) return fail(t, o, 0x80010706); if (unlikely(!(h->fl & 1))) return fail(t, o, 0x8001070e); if (unlikely(off < -1)) return fail(t, o, 0x8001070b); if (unlikely(n < 0)) return fail(t, o, 0x80010707); if (at && unlikely((at->fl & 0x3000) != 0)) return fail(t, o, 0x80010707); fn_00adfe40(&t->m); if (off == -1) { off = h->pos; h->pos = mn(h2->sz, off + n); } h->n++; V v; v.se2(&h->v); fn_00adfd88(&t->m); if (h->fl & 0x300) o->fl |= 14; o->ty = 10; o->st = 1; cp(&o2->nm, &h2->nm); o2->v.set(&v); o->a112 = off; o->a184 = off; o->a160 = h2; return fn_00ad2178(t, o); }
// as ._Z1fP1TP2AtP2FhPvxx 00ad824c
