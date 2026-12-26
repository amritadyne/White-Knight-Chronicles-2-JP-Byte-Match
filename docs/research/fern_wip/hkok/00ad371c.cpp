extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct Nm { const char* s; u32 h; };
struct At { u32 z[5]; u32 fl; };
struct Bf { u64 z[32]; u64 a, b; };
struct Op { u32 z[16]; int ty; int er; Nm nm; u32 z80; u32 w84; u32 z2[6]; u64 a112, a120, a128; u64 a136; const void* a144; u32 z3[5]; u64 a168; u64 z4; u64 a184; const void* a192; u32 z5[3]; u32 st; };
extern "C" { u32 fn_00aceee0(const char*); }
struct T;
extern "C" { static __attribute__((noinline)) Op* fn_00acf5e4(T* a0, At* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) Op* fn_00ad20bc(T* a0, Op* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) Op* fn_00ad2178(T* a0, Op* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
static inline void sn(Nm* n, const char* s) { n->s = s; n->h = fn_00aceee0(s); }
static inline Op* fail(T* t, Op* o, int e) { o->er = e; return fn_00ad20bc(t, o); }
static inline bool e0(const char* p) { return p == 0 || *p == 0; }
static inline bool e1(const char* p) { return !(p && *p); }
static inline bool e2(const char* p) { if (p == 0) return true; return *p == 0; }
static inline bool e3(const char* p) { return p != 0 && *p != 0; }
static inline int e4(const char* p) { return p == 0 || *p == 0; }
static inline int e5(const char* p) { return p ? *p == 0 : 1; }
Op* f(T* t, At* at, const char* path) { Op* o = fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; o->st = 1; o->ty = 14; sn(&o->nm, path); if (unlikely(unlikely(path == 0) || unlikely(*path == 0))) return fail(t, o, 0x80010705); if (at && unlikely((at->fl & ~0x880) != 0)) return fail(t, o, 0x80010707); return fn_00ad2178(t, o); }
// as ._Z1fP1TP2AtPKc 00ad371c
