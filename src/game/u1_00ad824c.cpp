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
struct M_00ad824c { u64 z[5]; }; struct T_00ad824c { u8 z[288]; M_00ad824c m; }; struct At_00ad824c { u32 z[5]; int fl; }; struct V_00ad824c { void* a; u32 b, c; u64 d; u32 e; V_00ad824c() {} void set(const V_00ad824c* p) {a = p->a; b = p->b; d = p->d; c = p->c; e = p->e;} void se2(const V_00ad824c* p) {a = p->a; b = p->b; c = p->c; d = p->d; e = p->e;} V_00ad824c(const V_00ad824c& o) { const V_00ad824c* p = &o; a = p->a; b = p->b; c = p->c; d = p->d; e = p->e; } V_00ad824c& operator=(const V_00ad824c& o) { const V_00ad824c* p = &o; a = p->a; b = p->b; d = p->d; c = p->c; e = p->e; return *this; } bool eq(const V_00ad824c& o) const { return a == o.a && b == o.b && c == o.c && d == o.d && e == o.e; } };
struct Nm_00ad824c { const char* s; u32 h; }; extern  V_00ad824c nv __asm__("lbl_0153d210");
struct V2_00ad824c { u32 a, b, c; u64 d; u32 e; }; struct Fh_00ad824c { u32 z[2]; T_00ad824c* t; u32 z1; V_00ad824c v; Nm_00ad824c nm; u64 z2; s64 pos; s64 sz; u32 fl; int n; };
struct Op_00ad824c { u32 z[7]; u32 fl; u32 z7[8]; u32 ty; u32 er; Nm_00ad824c nm; V_00ad824c v; s64 a112, a120, a128, a136; void* a144; u32 z4[3]; Fh_00ad824c* a160; u32 z5; s64 a168, a176, a184; void* a192; u32 z6[3]; u32 st; };
extern "C" { bool fn_00c5f30c(Fh_00ad824c*); void fn_00adfe40(M_00ad824c*); void fn_00adfd88(M_00ad824c*); static __attribute__((noinline)) Op_00ad824c* stub_fn_00acf5e4(T_00ad824c* a0, At_00ad824c* a1) { Op_00ad824c* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; }
static __attribute__((noinline)) Op_00ad824c* stub_fn_00ad20bc(T_00ad824c* a0, Op_00ad824c* a1) { Op_00ad824c* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; }
static __attribute__((noinline)) Op_00ad824c* stub_fn_00ad2178(T_00ad824c* a0, Op_00ad824c* a1) { Op_00ad824c* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; }
}
struct Op_tw_00ad824c : Op_00ad824c {}; struct Fh_tw_00ad824c : Fh_00ad824c {};
struct T_tw_00ad824c : T_00ad824c {};
static inline Op_00ad824c* fail(T_00ad824c* t, Op_00ad824c* o, u32 e) { o->er = e; return stub_fn_00ad20bc(t, o); }
static inline Op_00ad824c* fai2(T_00ad824c* t, Op_00ad824c* o, Op_00ad824c* p, u32 e) { p->er = e; return stub_fn_00ad20bc(t, o); }
static inline void cp(Nm_00ad824c* d, const Nm_00ad824c* n) {u32 s = (u32)n->s; u32 r = 0; if (*(const u8*)s != 0) r = s; d->s = (const char*)r; d->h = n->h;}
static inline const s64& mn(const s64& a, const s64& b) { if (b < a) return b; return a; }
static inline const s64& mx(const s64& a, const s64& b) { if (a < b) return b; return a; }
struct Lk_00ad824c { M_00ad824c* m; Lk_00ad824c(M_00ad824c* a) : m(a) { fn_00adfe40(m); } ~Lk_00ad824c() { fn_00adfd88(m); } };
Op_00ad824c* f_00ad824c(T_00ad824c* t, At_00ad824c* at, Fh_00ad824c* h, void* d, s64 n, s64 off) { Op_00ad824c* o = stub_fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; Op_tw_00ad824c* o2 = (Op_tw_00ad824c*)o; Fh_tw_00ad824c* h2 = (Fh_tw_00ad824c*)h; o->a144 = d; o->a192 = d; o->a128 = n; o->a168 = n; o->a112 = off; o->a184 = off; if (unlikely(!fn_00c5f30c(h)) || unlikely(h->t != t)) return fail(t, o, 0x80010706); if (unlikely(!(h->fl & 1))) return fail(t, o, 0x8001070e); if (unlikely(off < -1)) return fail(t, o, 0x8001070b); if (unlikely(n < 0)) return fail(t, o, 0x80010707); if (at && unlikely((at->fl & 0x3000) != 0)) return fail(t, o, 0x80010707); fn_00adfe40(&t->m); if (off == -1) { off = h->pos; h->pos = mn(h2->sz, off + n); } h->n++; V_00ad824c v; v.se2(&h->v); fn_00adfd88(&t->m); if (h->fl & 0x300) o->fl |= 14; o->ty = 10; o->st = 1; cp(&o2->nm, &h2->nm); o2->v.set(&v); o->a112 = off; o->a184 = off; o->a160 = h2; return stub_fn_00ad2178(t, o); }
// as ._Z10f_00ad824cP10T_00ad824cP11At_00ad824cP11Fh_00ad824cPvxx 00ad824c
