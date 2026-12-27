extern "C" void stub_any();
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct Nm_00ad2c94 { const char* s; u32 h; };
struct At_00ad2c94 { u32 z[5]; u32 fl; u32 z6, z7, cb; };
struct Bf_00ad2c94 { char s[256]; u64 a, b; };
struct V_00ad2c94 { u32 a, b, c; u64 d; u32 e; V_00ad2c94& operator=(const V_00ad2c94& o) { if (this != &o) { c = o.c; e = o.e; d = o.d; b = o.b; a = o.a; } return *this; } }; extern V_00ad2c94 nv __asm__("lbl_NV");
struct Op_00ad2c94 { u32 z[7]; u32 fl; u32 z1[8]; int ty; int er; Nm_00ad2c94 nm; V_00ad2c94 v; u64 a112, a120, a128; u64 a136; u32 a144; u16 a148; u16 z148; u32 z3[2]; void* a160; u64 a168; u64 z4; u64 a184; void* a192; u32 z5[3]; u32 st; };
struct Oq_00ad2c94 { u32 z[7]; u32 fl; u32 z1[8]; int ty; int er; Nm_00ad2c94 nm; u32 w80, w84; };
extern "C" { u32 fn_00aceee0(const char*); }
struct T_00ad2c94;
extern "C" { static __attribute__((noinline)) Op_00ad2c94* stub_fn_00acf5e4(T_00ad2c94* a0, At_00ad2c94* a1) { Op_00ad2c94* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) Op_00ad2c94* stub_fn_00ad20bc(T_00ad2c94* a0, Op_00ad2c94* a1) { Op_00ad2c94* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) Op_00ad2c94* stub_fn_00ad2178(T_00ad2c94* a0, Op_00ad2c94* a1) { Op_00ad2c94* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) int stub_fn_00acf180(u32 a0) { int r; __asm__("" : "=r"(r) : "r"(a0)); stub_any(); return r; } }
static inline Nm_00ad2c94& sn(Nm_00ad2c94* n, const char* s) { n->s = s; n->h = fn_00aceee0(n->s); return *n; }
static inline Op_00ad2c94* fail(T_00ad2c94* t, Op_00ad2c94* o, int e) { o->er = e; return stub_fn_00ad20bc(t, o); }
static inline bool badat(At_00ad2c94* at, u32 m) { return at != 0 && (at->fl & m) != 0; }
static inline bool bada(At_00ad2c94* at) { return at && unlikely((at->fl & ~0x880) != 0); }
extern "C" { static __attribute__((noinline)) void* stub_fn_00ad1df4(T_00ad2c94* a0, u32 a1, const char* a2) { void* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2)); stub_any(); return r; } }
static inline u64 b64(u64 m) { return m & 2; }
static inline bool b642(u64 m) { return (m & 2) != 0; }
static inline s64 bs(s64 m) { return m & 2; }
static inline long bt(unsigned long m, int i) { return (m >> i) & 1; }
static inline long bt2(unsigned long m, int i) { return m & (1UL << i); }
Op_00ad2c94* f_00ad2c94(T_00ad2c94* t, At_00ad2c94* at, const char* path, u32 m, void** out) { if (likely(out != 0)) *out = 0; Op_00ad2c94* o = stub_fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; if (unlikely(out == 0)) return fail(t, o, 0x80010707); if (unlikely(unlikely(path == 0) || unlikely(path[0] == 0))) return fail(t, o, 0x80010705); if (unlikely(m == 0)) return fail(t, o, 0x80010707); if (at && unlikely((at->fl & ~0x880) != 0)) return fail(t, o, 0x80010707); bool ro = (m & 0x1c) != 0; if (ro && unlikely(!(((u64)m & 2) >> 1))) return fail(t, o, 0x80010707); if (unlikely((m & 0x300) != 0)) { if ((m & ~0x381) != 0) return fail(t, o, 0x80010707); if (stub_fn_00acf180(m & 0x300) > 1) return fail(t, o, 0x80010707); if ((m & 0x100) && (at == 0 || at->cb == 0)) return fail(t, o, 0x80010707); } void* h = stub_fn_00ad1df4(t, m, path); *out = h; if (unlikely(h == 0)) return fail(t, o, 0x8001070a); o->a192 = out; o->a168 = 4; o->st = 7; o->ty = 9; o->a148 = m; sn(&o->nm, path); o->a160 = h; return stub_fn_00ad2178(t, o); }
// as ._Z10f_00ad2c94P10T_00ad2c94P11At_00ad2c94PKcjPPv 00ad2c94
