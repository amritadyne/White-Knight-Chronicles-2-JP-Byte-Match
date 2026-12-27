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
struct T; struct At; struct V { void* a; void* b; void* c; u64 d; u32 e; void set(const V* p) { a = p->a; b = p->b; c = p->c; d = p->d; e = p->e; } bool operator==(const V& o) const { return a == o.a && b == o.b && c == o.c && d == o.d && e == o.e; } bool eq(const V& o) const { return a == o.a && b == o.b && c == o.c && d == o.d && e == o.e; } };
struct Nm { const char* s; u32 h; }; extern  V nv __asm__("lbl_0153d210");
struct Fh { u32 z[2]; T* t; u32 z1; V v; Nm nm; u64 z2; s64 pos; s64 sz; int fl; int n; };
struct Op { u32 z[7]; u32 fl; u32 z7[8]; u32 ty; u32 er; Nm nm; V v; s64 a112, a120, a128, a136; void* a144; u32 z4[3]; Fh* a160; u32 z5; s64 a168, a176, a184; void* a192; u32 z6[3]; u32 st; };
extern "C" { bool fn_00c5f30c(Fh*); static __attribute__((noinline)) void fn_00ad3ea4(T* a0, Fh* a1) { __asm__ volatile("" : : "r"(a0), "r"(a1) : "memory"); stub_any(); } static __attribute__((noinline)) Op* fn_00acf5e4(T* a0, At* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; }
static __attribute__((noinline)) Op* fn_00ad20bc(T* a0, Op* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; }
static __attribute__((noinline)) Op* fn_00ad2178(T* a0, Op* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; }
}
struct Op_tw : Op {}; struct Fh_tw : Fh {};
static inline Op* fail(T* t, Op* o, u32 e) { o->er = e; return fn_00ad20bc(t, o); }
static inline Op* fai2(T* t, Op* o, Op* p, u32 e) { p->er = e; return fn_00ad20bc(t, o); }
static inline void cp(Nm* d, const Nm* n) { u32 s = (u32)n->s; u32 r = 0; if (*(const u8*)s != 0) r = s; d->s = (const char*)r; d->h = n->h; }
Op* f(T* t, At* at, Fh* h) { Op* o = fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; Op_tw* o2 = (Op_tw*)o; Fh_tw* h2 = (Fh_tw*)h; if (unlikely(!fn_00c5f30c(h)) || unlikely(h->t != t)) return fail(t, o, 0x80010706); if (h->fl & 0x200) o->fl |= 0x2000; V v; v.set(&h->v); if (v.eq(nv)) { fn_00ad3ea4(t, h); return fn_00ad20bc(t, o); } o->ty = 13; o->st = 8; cp(&o2->nm, &h2->nm); o2->v.set(&v); o->a160 = h2; o->a192 = h2; return fn_00ad2178(t, o); }