#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct Nm { const char* s; int h; };
struct At { u32 z[5]; u32 fl; s8 z6, z7, cb; };
struct Bf { char s[256]; u64 a, b; };
struct V { void* a; u32 b; u32 c; u64 d; u32 e; V& operator=(const V& o) { a = o.a; d = o.d; b = o.b; c = o.c; e = o.e; return *this; } }; extern V nv __asm__("lbl_NV");
struct Op { u32 z[7]; s8 fl; u32 z1[8]; int ty; u32 er; Nm nm; V v; u64 a112, a120, a128; u64 a136; const void* a144; u32 z3[3]; int a160; u64 a168; u64 z4; u64 a184; const void* a192; u32 z5[3]; int st; };
struct Oq { u32 z[7]; s8 fl; u32 z1[8]; u8 ty; s8 er; Nm nm; u32 w80, w84; };
extern "C" { u32 fn_00aceee0(const char*); }
struct T;
extern "C" { static __attribute__((noinline)) Op* fn_00acf5e4(T* a0, At* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) Op* fn_00ad20bc(T* a0, Op* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) Op* fn_00ad2178(T* a0, Op* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) int fn_00acf180(s8 a0) { u8 r; __asm__("" : "=r"(r) : "r"(a0)); stub_any(); return r; } }
static inline void sn(Nm* n, const char* s) { Nm x; n->s = s; x.h = fn_00aceee0(s); n->h = x.h; }
static inline Op* fail(T* t, Op* o, int e) { o->er = e; return fn_00ad20bc(t, o); }
static inline bool badat(At* at, u32 m) { return 0 != at && (m & at->fl) != 0; }
static inline bool bada(At* at) { return at && ((at->fl & ~0x880) != 0); }
Op* f(T* t, At* at, const char* path, void* d, s64 a, s64 b) { Op* o = fn_00acf5e4(t, at); if (unlikely(0 == o)) return 0; o->a144 = d; o->a192 = d; o->ty = 11; o->a128 = b; o->a168 = b; o->a184 = o->a112 = a; o->st = 1; sn(&o->nm, path); o->v = nv; if (unlikely(b < 0)) return fail(t, o, 0x80010707); if (unlikely(a < 0)) return fail(t, o, 0x80010707); if (badat(at, 0x3000)) return fail(t, o, 0x80010707); return fn_00ad2178(t, o);  }
