#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
static inline const char* nz(const char* p) { return *p ? p : 0; }
struct Nm { const char* s; u32 h; void set(const Nm& o) { s = (*o.s != 0) ? o.s : (const char*)0; h = o.h; } };
struct At { u32 z[5]; u32 fl; u32 z6, z7, cb; };
struct V { u32 a, b, c; u64 d; u32 e; bool operator==(const V& o) const { return o.a == a && o.b == b && o.c == c && o.d == d && o.e == e; } V& operator=(const V& o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; return *this; } }; extern const V nv __asm__("lbl_NV");
struct T; struct S_ { u32 z[2]; T* t; u32 z3; V v; Nm nm; u32 z4[6]; u32 fl; };
struct Op { u32 z[7]; u32 fl; u32 z1[8]; int ty; int er; Nm nm; V v; u64 a112, a120, a128; u64 a136; const void* a144; u32 z3[3]; S_* a160; u64 a168; u64 z4; u64 a184; S_* a192; u32 z5[3]; u32 st; };
extern "C" bool fn_00c5f30c(void*);
extern "C" { static __attribute__((noinline)) Op* fn_00acf5e4(T* a0, At* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) Op* fn_00ad20bc(T* a0, Op* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) Op* fn_00ad2178(T* a0, Op* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) void fn_00ad3ea4(T* a0, S_* a1) { __asm__ volatile("" : : "r"(a0), "r"(a1) : "memory"); stub_any(); } }
static inline Op* fail(T* t, Op* o, int e) { o->er = e; return fn_00ad20bc(t, o); }
Op* f(T* t, At* at, S_* s) { Op* o = fn_00acf5e4(t, at); if (o == 0) return 0; if (unlikely(!fn_00c5f30c(s)) || unlikely(s->t != t)) return fail(t, o, 0x80010706); V v; v = s->v; if (v == nv) { return fail(t, o, 0); } else if ((s->fl & 2) == 0) { return fail(t, o, 0x80010706); } o->ty = 12; o->a160 = s; o->nm.set(s->nm); o->st = 1; o->v = v; return fn_00ad2178(t, o);  }
// as ._Z1fP1TP2AtP2S_ 00ad27d4
