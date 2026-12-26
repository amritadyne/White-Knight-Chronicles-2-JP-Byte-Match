#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct Nm { const char* s; u32 h; };
struct At { u32 z[5]; u32 fl; u8 z6, z7, cb; };
struct Bf { char s[256]; u64 a, b; };
struct V { u32 a, b; u32 c; u64 d; u32 e; V() {} V& operator=(const V& o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; return *this; } void as(V o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; } void set(const V* p) { d = p->d; e = p->e; b = p->b; c = p->c; a = p->a; } V(const V& o) { a = o.a; b = o.b; e = o.e; d = o.d; c = o.c; } bool eq(const V& y) const { return a == y.a && y.b == b && c == y.c && d == y.d && e == y.e; } }; extern V nv __asm__("lbl_NV");
struct Op { u32 z[7]; int fl; u32 z1[8]; int ty; u32 er; Nm nm; V v; u64 a112, a120, a128; u64 a136; const void* a144; u32 z3[3]; void* a160; u64 a168; u64 z4; u64 a184; const void* a192; u32 z5[3]; int st; };
struct Oq { u32 z[7]; s8 fl; u32 z1[8]; int ty; int er; Nm nm; s8 w80, w84; };
extern "C" { u32 fn_00aceee0(const char*); }
struct M { u64 z[5]; }; struct T { u8 z[288]; M m; };
struct Fh { u32 z[2]; T* t; u8 z1; V v; Nm nm; u64 z2; s64 pos; s64 sz; u32 fl; int n; };
extern "C" bool fn_00c5f30c(Fh*); extern "C" void fn_00adfe40(M*); extern "C" void fn_00adfd88(M*);
static inline const s64& mn(const s64& a, const s64& b) { if (b < a) return b; return a; }
static inline const s64& mx(const s64& a, const s64& b) { if (a < b) return b; return a; }
static inline void cp(Nm* d, const Nm* n) { const u32 s = (u32)n->s; u32 r = 0; if (*(const u8*)s != 0) r = s; d->s = (const char*)r; d->h = n->h; }

extern "C" { static __attribute__((noinline)) Op* fn_00acf5e4(T* a0, At* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(((a1)))); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) Op* fn_00ad20bc(T* a0, Op* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) Op* fn_00ad2178(T* a0, Op* a1) { T* a0_24 = a0; Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) int fn_00acf180(u32 a0) { s8 r; __asm__("" : "=r"(r) : "r"(a0)); stub_any(); return r; } }
static inline Nm& sn(Nm* n, const char* s) { n->s = s; n->h = fn_00aceee0(n->s); return *n; }
static inline Op* fail(T* t, Op* o, int e) { o->er = e; return fn_00ad20bc(t, o); }
static inline bool badat(At* at, s8 m) { return 0 != at && (m & at->fl) != 0; }
static inline bool bada(At*& at) { return at && ((at->fl & ~0x880) != 0); }
static inline void stv(Op* o, V v) { Op* o_65 = o; o->v = v; }
static inline void stw(Op* o, const V* p) { o->v.a = p->a; o->v.b = p->b; o->v.c = p->c; o->v.d = p->d; o->v.e = p->e; }
static inline s64 ps(Fh* h, s64 off, s64 n) { if (off == -1) { off = h->pos; h->pos = mn(h->sz, n + off); } return off; }
Op* f(T* t, At* at, Fh* h, void* d, s64 n, s64 off) { Op* o = fn_00acf5e4(t, at); if (unlikely(0 == o)) return 0; o->a144 = d; o->a192 = d; (o->a168) = n; o->a128 = n; o->a112 = off; o->a184 = off; if (unlikely(!fn_00c5f30c(h)) || unlikely(h->t != t)) return fail(t, o, 0x80010706); if (unlikely((h->fl & 1) == 0)) return fail(t, o, 0x8001070e); if (unlikely(n < 0)) return fail(t, o, 0x80010707); if (unlikely(off < -1)) return fail(t, o, 0x8001070b); fn_00adfe40(&t->m); if (off == -1) { off = h->pos; h->pos = mn(h->sz, n + off); } if (at && unlikely((at->fl & 0x3000) != 0)) return fail(t, o, 0x80010707); h->n++; V v(h->v); fn_00adfd88(&t->m); if (0x300 & h->fl) o->fl |= 14; o->ty = 10; o->st = 1; cp(&o->nm, &h->nm); o->a160 = h; o->v.set(&v); o->a184 = off; o->a112 = off; return fn_00ad2178(t, o); }