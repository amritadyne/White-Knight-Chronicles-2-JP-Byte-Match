extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct Nm_00ad268c { const char* s; u32 h; };
struct At_00ad268c { u32 z[5]; u32 fl; u32 z6, z7, cb; };
struct Bf_00ad268c { char s[256]; u64 a, b; };
struct V_00ad268c { u32 a, b, c; u64 d; u32 e; }; extern const V_00ad268c nv __asm__("lbl_NV");
struct Op_00ad268c { u32 z[7]; u32 fl; u32 z1[8]; int ty; int er; Nm_00ad268c nm; V_00ad268c v; u64 a112, a120, a128; u64 a136; const void* a144; u32 z3[3]; void* a160; u64 a168; u64 z4; u64 a184; const void* a192; u32 z5[3]; u32 st; };
struct Oq_00ad268c { u32 z[7]; u32 fl; u32 z1[8]; int ty; int er; Nm_00ad268c nm; u32 w80, w84; };
extern "C" { u32 fn_00aceee0(const char*); }
struct T_00ad268c;
extern "C" { static __attribute__((noinline)) Op_00ad268c* stub_fn_00acf5e4(T_00ad268c* a0, At_00ad268c* a1) { Op_00ad268c* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) Op_00ad268c* stub_fn_00ad20bc(T_00ad268c* a0, Op_00ad268c* a1) { Op_00ad268c* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) Op_00ad268c* stub_fn_00ad2178(T_00ad268c* a0, Op_00ad268c* a1) { Op_00ad268c* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) int stub_fn_00acf180(u32 a0) { int r; __asm__("" : "=r"(r) : "r"(a0)); stub_any(); return r; } }
static inline void sn(Nm_00ad268c* n, const char* s) { n->s = s; n->h = fn_00aceee0(s); }
static inline Op_00ad268c* fail(T_00ad268c* t, Op_00ad268c* o, int e) { o->er = e; return stub_fn_00ad20bc(t, o); }
static inline bool badat(At_00ad268c* at, u32 m) { return at != 0 && (at->fl & m) != 0; }
static inline bool bada(At_00ad268c* at) { return at && unlikely((at->fl & ~0x880) != 0); }
Op_00ad268c* f_00ad268c(T_00ad268c* t, At_00ad268c* at, const char* path, void* d) { Op_00ad268c* o = stub_fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; if (at && unlikely((at->fl & ~0x880) != 0)) return fail(t, o, 0x80010707); if (path == 0 || d == 0) return fail(t, o, 0x80010707); o->a144 = d; sn(&o->nm, path); o->st = 1; o->ty = 18; return stub_fn_00ad2178(t, o);  }
// as ._Z10f_00ad268cP10T_00ad268cP11At_00ad268cPKcPv 00ad268c
