extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct Nm_00ad24e8 { const char* s; u32 h; };
struct At_00ad24e8 { u32 z[5]; u32 fl; u32 z6, z7, cb; };
struct Bf_00ad24e8 { char s[256]; u64 a, b; };
struct V_00ad24e8 { u32 a, b, c; u64 d; u32 e; }; extern const V_00ad24e8 nv __asm__("lbl_NV");
struct Op_00ad24e8 { u32 z[7]; u32 fl; u32 z1[8]; int ty; int er; Nm_00ad24e8 nm; V_00ad24e8 v; u64 a112, a120, a128; u64 a136; const void* a144; u32 z3[3]; void* a160; u64 a168; u64 z4; u64 a184; const void* a192; u32 z5[3]; u32 st; };
struct Oq_00ad24e8 { u32 z[7]; u32 fl; u32 z1[8]; int ty; int er; Nm_00ad24e8 nm; u32 w80, w84; };
extern "C" { u32 fn_00aceee0(const char*); }
struct T_00ad24e8;
extern "C" { static __attribute__((noinline)) Op_00ad24e8* stub_fn_00acf5e4(T_00ad24e8* a0, At_00ad24e8* a1) { Op_00ad24e8* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) Op_00ad24e8* stub_fn_00ad20bc(T_00ad24e8* a0, Op_00ad24e8* a1) { Op_00ad24e8* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) Op_00ad24e8* stub_fn_00ad2178(T_00ad24e8* a0, Op_00ad24e8* a1) { Op_00ad24e8* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) int stub_fn_00acf180(u32 a0) { int r; __asm__("" : "=r"(r) : "r"(a0)); stub_any(); return r; } }
static inline void sn(Nm_00ad24e8* n, const char* s) { n->s = s; n->h = fn_00aceee0(s); }
static inline Op_00ad24e8* fail(T_00ad24e8* t, Op_00ad24e8* o, int e) { o->er = e; return stub_fn_00ad20bc(t, o); }
static inline bool badat(At_00ad24e8* at, u32 m) { return at != 0 && (at->fl & m) != 0; }
static inline bool bada(At_00ad24e8* at) { return at && unlikely((at->fl & ~0x880) != 0); }
Op_00ad24e8* f_00ad24e8(T_00ad24e8* t, At_00ad24e8* at, const char* path, u32 a, u64 b, u32 c, void* d) { Op_00ad24e8* o = stub_fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; if (at && unlikely((at->fl & ~0x880) != 0)) return fail(t, o, 0x80010707); if (path == 0 || d == 0) return fail(t, o, 0x80010707); sn(&o->nm, path); o->a112 = a; o->a136 = c; o->a128 = b; o->a144 = d; o->st = 1; o->ty = 19; return stub_fn_00ad2178(t, o);  }
// as ._Z10f_00ad24e8P10T_00ad24e8P11At_00ad24e8PKcjyjPv 00ad24e8
