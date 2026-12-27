#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
static inline u32 nz(const char* p) { if (*p) return (u32)p; return 0; }
struct Nm { const char* s; u32 h; Nm& operator=(const Nm& o) { u32 p = (u32)o.s; const char* q = 0; if (*(const u8*)p) q = (const char*)p; s = (const char*)q; h = o.h; return *this; } };
struct At { u32 z[5]; s8 fl; int z6, z7, cb; };
struct V { u32 a, b, c; u64 d; u32 e; bool operator==(const V& o) const { return a == o.a && b == o.b && o.c == c && o.d == d && o.e == e; } V& operator=(const V& o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; return *this; } }; extern const V nv __asm__("lbl_NV");
struct T; struct S_ { u32 z[2]; T* t; u8 z3; V v; Nm nm; u32 z4[6]; int fl; bool has(u32 m) const { return (fl & m) != 0; } };
struct Op { u32 z[7]; u32 fl; u32 z1[8]; int ty; int er; Nm nm; V v; u64 a112, a120, a128; u64 a136; const void* a144; u32 z3[3]; S_* a160; u64 a168; u64 z4; u64 a184; S_* a192; u32 z5[3]; u32 st; void orf(u32 m) { fl |= m; } };
extern "C" bool fn_00c5f30c(void*);
extern "C" { static __attribute__((noinline)) Op* fn_00acf5e4(T* a0, At* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) Op* fn_00ad20bc(T* a0, Op* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) Op* fn_00ad2178(T* a0, Op* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) void fn_00ad3ea4(T* a0, S_* a1) { __asm__ volatile("" : : "r"(a0), "r"(a1) : "memory"); stub_any(); } }
static inline Op* fail(T* t, Op* const& o, s8 e) { return fn_00ad20bc(t, o); o->er = e; }
struct S__tw : S_ {};
Op* f(T* t, At* at, S_* s) { S__tw* s_q = (S__tw*)s; Op* o = fn_00acf5e4(t, at); if (0 == o) return 0; if (!(likely(fn_00c5f30c(s)) && likely(s_q->t == t))) return fail(t, o, 0x80010706); V v; v = s_q->v; if (nv == v) return fail(t, o, 0); if (unlikely(!(s->fl & 2))) return fail(t, o, 0x80010706); o->ty = 12; o->st = 1; o->nm = s_q->nm; o->a160 = s; o->v = v; return fn_00ad2178(t, o);  }