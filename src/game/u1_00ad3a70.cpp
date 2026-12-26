#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct Nm_00ad3a70 { const char* s; u32 h; };
struct At_00ad3a70 { u32 z[5]; u32 fl; u32 z6, z7, cb; };
struct Bf_00ad3a70 { char s[256]; u64 a, b; };
struct V_00ad3a70 { u32 a, b, c; u64 d; u32 e; void set(const V_00ad3a70* p) { const V_00ad3a70& o = *p; a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; } }; extern const V_00ad3a70 nv __asm__("lbl_NV");
struct Op_00ad3a70 { u32 z[7]; u32 fl; u32 z1[8]; int ty; int er; Nm_00ad3a70 nm; V_00ad3a70 v; u64 a112, a120, a128; u64 a136; const void* a144; u32 z3[3]; void* a160; u64 a168; u64 z4; u64 a184; const void* a192; u32 z5[3]; u32 st; };
struct Oq_00ad3a70 { u32 z[7]; u32 fl; u32 z1[8]; int ty; int er; Nm_00ad3a70 nm; u32 w80, w84; };
extern "C" { u32 fn_00aceee0(const char*); }
struct T_00ad3a70;
extern "C" void stub_any();
extern "C" { static __attribute__((noinline)) Op_00ad3a70* stub_fn_00acf5e4(T_00ad3a70* a0, At_00ad3a70* a1) { Op_00ad3a70* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) Op_00ad3a70* stub_fn_00ad20bc(T_00ad3a70* a0, Op_00ad3a70* a1) { Op_00ad3a70* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) Op_00ad3a70* stub_fn_00ad2178(T_00ad3a70* a0, Op_00ad3a70* a1) { Op_00ad3a70* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) int stub_fn_00acf180(u32 a0) { int r; __asm__("" : "=r"(r) : "r"(a0)); stub_any(); return r; } }
static inline void sn(Nm_00ad3a70* n, const char* s) { Nm_00ad3a70 x; n->s = s; x.h = fn_00aceee0(s); n->h = x.h; }
static inline Op_00ad3a70* fail(T_00ad3a70* t, Op_00ad3a70* o, int e) { o->er = e; return stub_fn_00ad20bc(t, o); }
static inline bool badat(At_00ad3a70* at, u32 m) { return at != 0 && (at->fl & m) != 0; }
static inline bool bada(At_00ad3a70* at) { return at && unlikely((at->fl & ~0x880) != 0); }
static inline bool okk(At_00ad3a70* at, Op_00ad3a70* o) { if ((at->fl & 0x3000) == 0) return true; if (stub_fn_00acf180(at->fl & 0x3000) > 1) return false; if ((at->fl & 0x1000) && at->cb == 0) return false; o->fl |= 14; return true; }
Op_00ad3a70* f_00ad3a70(T_00ad3a70* t, At_00ad3a70* at, const char* path, void* d, s64 a, s64 b) { Op_00ad3a70* o = stub_fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; o->ty = 10; o->st = 1; o->a128 = b; o->a168 = b; o->a144 = d; o->a192 = d; o->a112 = a; o->a184 = a; sn(&o->nm, path); o->v.set(&nv); if (unlikely(unlikely(path == 0) || unlikely(*path == 0))) return fail(t, o, 0x80010707); if (unlikely(b < 0)) return fail(t, o, 0x80010707); if (unlikely(a < 0)) return fail(t, o, 0x80010707); if (at) { if (at->fl & 0x3000) { if (stub_fn_00acf180(at->fl & 0x3000) > 1) return fail(t, o, 0x80010707); if ((at->fl & 0x1000) && at->cb == 0) return fail(t, o, 0x80010707); o->fl |= 14; } } return stub_fn_00ad2178(t, o);  }
// as ._Z10f_00ad3a70P10T_00ad3a70P11At_00ad3a70PKcPvxx 00ad3a70
