#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
static inline u32 nz(const char* p) { if (*p) return (u32)p; return 0; }
struct Nm { const char* s; u32 h; Nm& operator=(const Nm& o) { const char* q = 0; if (*(const char*)o.s) q = (const char*)o.s; s = (const char*)q; h = o.h; return *this; } };
struct At { u32 z[5]; u32 fl; u32 z6, z7, cb; };
struct V { u32 a, b, c; u64 d; u32 e; bool operator==(const V& o) const { return o.a == a && o.b == b && o.c == c && o.d == d && o.e == e; } V& operator=(const V& o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; return *this; } }; extern const V nv __asm__("lbl_NV");
struct T; struct S_ { u32 z[2]; T* t; u32 z3; V v; Nm nm; u32 z4[6]; u32 fl; bool has(u32 m) const { return (fl & m) != 0; } };
struct Op { u32 z[7]; u32 fl; u32 z1[8]; int ty; int er; Nm nm; V v; u64 a112, a120, a128; u64 a136; const void* a144; u32 z3[3]; S_* a160; u64 a168; u64 z4; u64 a184; S_* a192; u32 z5[3]; u32 st; void orf(u32 m) { fl |= m; } };
extern "C" bool fn_00c5f30c(void*);
extern "C" { static __attribute__((noinline)) Op* fn_00acf5e4(T* a0, At* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) Op* fn_00ad20bc(T* a0, Op* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) Op* fn_00ad2178(T* a0, Op* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) void fn_00ad3ea4(T* a0, S_* a1) { __asm__ volatile("" : : "r"(a0), "r"(a1) : "memory"); stub_any(); } }
static inline Op* fail(T* t, Op* o, int e) { o->er = e; return fn_00ad20bc(t, o); }
Op* f(T* t, At* at, S_* s) { Op* o = fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; if (unlikely(!fn_00c5f30c(s)) || unlikely(s->t != t)) return fail(t, o, 0x80010706); if (s->fl & 0x200) o->orf(0x2000); V v; v = s->v; if (v == nv) { fn_00ad3ea4(t, s); return fn_00ad20bc(t, o); } o->ty = 13; o->st = 8; o->nm = s->nm; o->v = v; o->a192 = s; o->a160 = s; return fn_00ad2178(t, o);  }