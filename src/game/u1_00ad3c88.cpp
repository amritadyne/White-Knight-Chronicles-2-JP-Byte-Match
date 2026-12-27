extern "C" void stub_any();
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct Nm_00ad3c88 { const char* s; u32 h; };
struct At_00ad3c88 { u32 z[5]; int fl; u32 z1[2]; u32 a32; };
struct Bf_00ad3c88 { char s[256]; u64 a, b; };
struct V_00ad3c88 { void* a; u32 b; u32 c; u64 d; void* e; V_00ad3c88& operator=(const V_00ad3c88& o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; return *this; } }; extern V_00ad3c88 nv __asm__("lbl_NV");
struct Op_00ad3c88 { u32 z[7]; u32 fl; u32 z1[8]; int ty; int er; Nm_00ad3c88 nm; V_00ad3c88 v; u64 a112, a120, a128; u64 a136; const void* a144; u32 z3[3]; void* a160; u64 a168; u64 z4; u64 a184; const void* a192; u32 z5[3]; u32 st; };
struct Oq_00ad3c88 { u32 z[7]; u32 fl; u32 z1[8]; int ty; int er; Nm_00ad3c88 nm; u32 w80, w84; };
extern "C" { u32 fn_00aceee0(const char*); }
struct T_00ad3c88;
extern "C" { static __attribute__((noinline)) Op_00ad3c88* stub_fn_00acf5e4(T_00ad3c88* a0, At_00ad3c88* a1) { Op_00ad3c88* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) Op_00ad3c88* stub_fn_00ad20bc(T_00ad3c88* a0, Op_00ad3c88* a1) { Op_00ad3c88* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) Op_00ad3c88* stub_fn_00ad2178(T_00ad3c88* a0, Op_00ad3c88* a1) { Op_00ad3c88* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) int stub_fn_00acf180(u32 a0) { int r; __asm__("" : "=r"(r) : "r"(a0)); stub_any(); return r; } }
static inline void sn(Nm_00ad3c88* n, const char* s) { Nm_00ad3c88 x; n->s = s; x.h = fn_00aceee0(s); n->h = x.h; }
struct Op_tw_00ad3c88 : Op_00ad3c88 {};
static inline Op_00ad3c88* fail(T_00ad3c88* t, Op_00ad3c88* o, Op_00ad3c88* q, int e) { q->er = e; return stub_fn_00ad20bc(t, o); }
static inline bool badat(At_00ad3c88* at, u32 m) { return at != 0 && (at->fl & m) != 0; }
static inline bool bada(At_00ad3c88* at) { return at && unlikely((at->fl & ~0x880) != 0); }
static inline int ln(const char* p) { return *(const u8*)p; }
static inline bool em(const char* p) { return *(const u8*)p == 0; }
static inline bool em2(const char* p) { return p == 0 || *(const u8*)p == 0; }
static inline bool em3(const char* p) { bool b = *(const u8*)p == 0; return b; }
static inline int em4(const char* p) { return *(const u8*)p == 0; }
static inline bool ne(const char* p) { return *(const u8*)p != 0; }
static inline bool badx(At_00ad3c88* at) { return at && ((at->fl & 0x3000) && (stub_fn_00acf180(at->fl & 0x3000) > 1 || ((at->fl & 0x1000) && at->a32 == 0))); }
Op_00ad3c88* f_00ad3c88(T_00ad3c88* t, At_00ad3c88* at, const char* path, void* d, int k) { Op_00ad3c88* o = stub_fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; Op_tw_00ad3c88* o2 = (Op_tw_00ad3c88*)o; o->st = k; o->ty = 8; sn(&o->nm, path); if (k == 1) { o->a168 = 88; o->a192 = d; o->a144 = d; o->a128 = 88; } else { o->a192 = d; o->a168 = (k == 3) ? 8 : 1; } if (unlikely(unlikely(path == 0) || unlikely(*path == 0))) return fail(t, o, o, 0x80010707);  if (unlikely(d == 0)) return fail(t, o, o, 0x80010707);  if (at) { if (at->fl & 0x3000) { if (stub_fn_00acf180(at->fl & 0x3000) > 1) return fail(t, o, o, 0x80010707);  if ((at->fl & 0x1000) && at->a32 == 0) return fail(t, o, o, 0x80010707);  } } return stub_fn_00ad2178(t, o); }
// as ._Z10f_00ad3c88P10T_00ad3c88P11At_00ad3c88PKcPvi 00ad3c88
