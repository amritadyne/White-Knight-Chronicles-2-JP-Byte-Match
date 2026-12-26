extern "C" void stub_any();
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct Nm { const char* s; u32 h; };
struct At { u32 z[5]; u32 fl; u32 z6, z7, cb; };
struct Bf { char s[256]; u64 a, b; };
struct V { u32 a, b, c; u64 d; u32 e; void set(const V* p) { const V& o = *p; a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; } }; extern const V nv __asm__("lbl_NV");
struct Op { u32 z0[2]; s64 pr; s8 pp; u8 zz[7]; u32 z9; u32 fl; u32 z1[8]; int ty; int er; Nm nm; V v; u64 a112, a120, a128; u64 a136; u32 a144; u16 a148; u16 z148; u32 z3[2]; void* a160; u64 a168; u64 z4; u64 a184; const void* a192; u32 z5[3]; u32 st; };
struct Oq { u32 z[7]; u32 fl; u32 z1[8]; int ty; int er; Nm nm; u32 w80, w84; };
extern "C" { u32 fn_00aceee0(const char*); }
struct T;
extern "C" { static __attribute__((noinline)) Op* fn_00acf5e4(T* a0, At* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) Op* fn_00ad20bc(T* a0, Op* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) Op* fn_00ad2178(T* a0, Op* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) int fn_00acf180(u32 a0) { int r; __asm__("" : "=r"(r) : "r"(a0)); stub_any(); return r; } }
static inline Nm& sn(Nm* n, const char* s) { n->s = s; n->h = fn_00aceee0(n->s); return *n; }
static inline Op* fail(T* t, Op* o, int e) { o->er = e; return fn_00ad20bc(t, o); }
static inline bool badat(At* at, u32 m) { return at != 0 && (at->fl & m) != 0; }
static inline bool bada(At* at) { return at && unlikely((at->fl & ~0x880) != 0); }
extern "C" { static __attribute__((noinline)) void* fn_00ad1df4(T* a0, u32 a1, const char* a2) { void* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2)); stub_any(); return r; } }
Op* f(T* t, At* at, const char* path, s64 a, s64 b) { Op* o = fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; if (unlikely(unlikely(path == 0) || unlikely(path[0] == 0))) return fail(t, o, 0x80010705); if (unlikely(b < 0)) return fail(t, o, 0x80010707); if (unlikely(a < 0)) return fail(t, o, 0x80010707); if (at) { if (at->fl & 0x3000) return fail(t, o, 0x80010707); if (at->fl & 12) return fail(t, o, 0x80010707); } u32 m = (o->fl & 0x2000) ? 0x201 : 1; if (o->fl & 0x1000) m |= 0x100; void* h = fn_00ad1df4(t, 1, path); if (unlikely(h == 0)) return fail(t, o, 0x8001070a); o->ty = 9; o->a160 = h; o->a112 = a; o->pp = -128; o->a128 = b; o->st = 9; o->pr = 0x7fffffffffffffffLL; o->a184 = a; o->a168 = b; sn(&o->nm, path); o->a148 = m; o->v.set(&nv); return fn_00ad2178(t, o); }
// as ._Z1fP1TP2AtPKcxx 00ad336c
