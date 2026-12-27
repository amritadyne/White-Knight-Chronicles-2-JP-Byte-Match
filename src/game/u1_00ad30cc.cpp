#include "wkc2.h"
extern "C" void stub_any();
// the function starts at 12 mod 16 in the original file
__asm__(".text\n\tnop\n\tnop\n\tnop\n");
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct Nm_00ad30cc { const char* s; u32 h; };
struct At_00ad30cc { u32 z[5]; u32 fl; u32 z6, z7, cb; };
struct Bf_00ad30cc { char s[256]; u64 a, b; };
struct V_00ad30cc { u32 a, b, c; u64 d; u32 e; }; extern const V_00ad30cc nv __asm__("lbl_NV");
struct Op_00ad30cc { u32 z[7]; u32 fl; u32 z1[8]; int ty; int er; Nm_00ad30cc nm; u32 w80; void* w84; u32 z88[2]; u64 z96[2]; u64 a112, a120, a128; u64 a136; const void* a144; u32 z3[3]; void* a160; u64 a168; u64 z4; u64 a184; const void* a192; u32 z5[3]; u32 st; };
struct Oq_00ad30cc { u32 z[7]; u32 fl; u32 z1[8]; int ty; int er; Nm_00ad30cc nm; u32 w80, w84; };
extern "C" { u32 fn_00aceee0(const char*); }
struct T_00ad30cc;
extern "C" { static __attribute__((noinline)) Op_00ad30cc* stub_fn_00acf5e4(T_00ad30cc* a0, At_00ad30cc* a1) { Op_00ad30cc* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) Op_00ad30cc* stub_fn_00ad20bc(T_00ad30cc* a0, Op_00ad30cc* a1) { Op_00ad30cc* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) Op_00ad30cc* stub_fn_00ad2178(T_00ad30cc* a0, Op_00ad30cc* a1) { Op_00ad30cc* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) int stub_fn_00acf180(u32 a0) { int r; __asm__("" : "=r"(r) : "r"(a0)); stub_any(); return r; } }
static inline void sn(Nm_00ad30cc* n, const char* s) { n->s = s; n->h = fn_00aceee0(s); }
static inline Op_00ad30cc* fail(T_00ad30cc* t, Op_00ad30cc* o, int e) { o->er = e; return stub_fn_00ad20bc(t, o); }
static inline bool badat(At_00ad30cc* at, u32 m) { return at != 0 && (at->fl & m) != 0; }
static inline bool bada(At_00ad30cc* at) { return at && unlikely((at->fl & ~0x880) != 0); }
static inline bool bz(At_00ad30cc* at) { bool r = false; if (at) r = (at->fl & ~0x880) != 0; return r; }
static inline bool bz2(At_00ad30cc* at) { if (!at) return false; return (at->fl & ~0x880) != 0; }
struct Op_tw_00ad30cc : Op_00ad30cc {}; struct Bf_tw_00ad30cc : Bf_00ad30cc {};
static inline bool bx_(At_00ad30cc* at) { return at && (at->fl & ~0x880) != 0; }
static inline bool by_(At_00ad30cc* at) { return at ? (at->fl & ~0x880) != 0 : false; }
static inline bool bz_(At_00ad30cc* at) { bool r = false; if (at) r = (at->fl & ~0x880) != 0; return r; }
static inline void set8(Op_00ad30cc* o, u32 a, u32 b) { *(u32*)&o->w80 = a; *(u32*)&o->w84 = b; }
Op_00ad30cc* f_00ad30cc(T_00ad30cc* t, At_00ad30cc* at, Bf_00ad30cc* b, u32 x) { Op_00ad30cc* o = stub_fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; Op_tw_00ad30cc* o2 = (Op_tw_00ad30cc*)o; Bf_tw_00ad30cc* b2 = (Bf_tw_00ad30cc*)b; o->ty = 16; o->st = 1; o->a168 = 272; o->a144 = b; if (unlikely(b == 0)) return fail(t, o, 0x80010707); u32 bad = bz_(at); if (unlikely((bool)bad)) return fail(t, o, 0x80010707); sn(&o->nm, b->s); o->a112 = b->a; o->a128 = b->b; o->w80 = bad; o->w84 = (void*)x; return stub_fn_00ad2178(t, o); }
// as ._Z10f_00ad30ccP10T_00ad30ccP11At_00ad30ccP11Bf_00ad30ccj 00ad30cc
