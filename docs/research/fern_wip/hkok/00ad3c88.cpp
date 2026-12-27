extern "C" void stub_any();
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct Nm { const char* s; u32 h; };
struct At { u32 z[5]; int fl; u32 z1[2]; u32 a32; };
struct Bf { char s[256]; u64 a, b; };
struct V { void* a; u32 b; u32 c; u64 d; void* e; V& operator=(const V& o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; return *this; } }; extern V nv __asm__("lbl_NV");
struct Op { u32 z[7]; u32 fl; u32 z1[8]; int ty; int er; Nm nm; V v; u64 a112, a120, a128; u64 a136; const void* a144; u32 z3[3]; void* a160; u64 a168; u64 z4; u64 a184; const void* a192; u32 z5[3]; u32 st; };
struct Oq { u32 z[7]; u32 fl; u32 z1[8]; int ty; int er; Nm nm; u32 w80, w84; };
extern "C" { u32 fn_00aceee0(const char*); }
struct T;
extern "C" { static __attribute__((noinline)) Op* fn_00acf5e4(T* a0, At* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) Op* fn_00ad20bc(T* a0, Op* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) Op* fn_00ad2178(T* a0, Op* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) int fn_00acf180(u32 a0) { int r; __asm__("" : "=r"(r) : "r"(a0)); stub_any(); return r; } }
static inline void sn(Nm* n, const char* s) { Nm x; n->s = s; x.h = fn_00aceee0(s); n->h = x.h; }
struct Op_tw : Op {};
static inline Op* fail(T* t, Op* o, Op* q, int e) { q->er = e; return fn_00ad20bc(t, o); }
static inline bool badat(At* at, u32 m) { return at != 0 && (at->fl & m) != 0; }
static inline bool bada(At* at) { return at && unlikely((at->fl & ~0x880) != 0); }
static inline int ln(const char* p) { return *(const u8*)p; }
static inline bool em(const char* p) { return *(const u8*)p == 0; }
static inline bool em2(const char* p) { return p == 0 || *(const u8*)p == 0; }
static inline bool em3(const char* p) { bool b = *(const u8*)p == 0; return b; }
static inline int em4(const char* p) { return *(const u8*)p == 0; }
static inline bool ne(const char* p) { return *(const u8*)p != 0; }
static inline bool badx(At* at) { return at && ((at->fl & 0x3000) && (fn_00acf180(at->fl & 0x3000) > 1 || ((at->fl & 0x1000) && at->a32 == 0))); }
Op* f(T* t, At* at, const char* path, void* d, int k) { Op* o = fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; Op_tw* o2 = (Op_tw*)o; o->st = k; o->ty = 8; sn(&o->nm, path); if (k == 1) { o->a168 = 88; o->a192 = d; o->a144 = d; o->a128 = 88; } else { o->a192 = d; o->a168 = (k == 3) ? 8 : 1; } if (unlikely(unlikely(path == 0) || unlikely(*path == 0))) return fail(t, o, o, 0x80010707);  if (unlikely(d == 0)) return fail(t, o, o, 0x80010707);  if (at) { if (at->fl & 0x3000) { if (fn_00acf180(at->fl & 0x3000) > 1) return fail(t, o, o, 0x80010707);  if ((at->fl & 0x1000) && at->a32 == 0) return fail(t, o, o, 0x80010707);  } } return fn_00ad2178(t, o); }
// as ._Z1fP1TP2AtPKcPvi 00ad3c88
