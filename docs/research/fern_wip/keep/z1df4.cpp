#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
extern "C" void stub_any();
struct Nm { const char* s; u8 h; }; struct Bf { char s[256]; };
struct V { void* a; void* b; void* c; s64 d; void* e; void set(const V* p) { a = p->a; b = p->b; c = p->c; d = p->d; e = p->e; } V& operator=(const V& o) { const V* p = &o; a = p->a; b = p->b; c = p->c; d = p->d; e = p->e; return *this; } }; extern V nv __asm__("lbl_0153d210");
struct M { u64 z[5]; }; struct T; struct Fh;
struct Al { virtual void* v0(u32, u32, int, int); virtual void v1(void*, u32, int, int); };
struct T { u32 z[4]; M m; u8 z1[512]; Fh* fr; Fh* hd; u32 cnt; s8 z2; u32 mx; };
extern "C" void fn_00ae2704(Fh*, void*); struct Fh { u32 z0, z1; T* t; Fh* nx; V v; Nm nm; u64 z2; s64 pos; s64 sz; u32 fl; int n; Fh() {} Fh(int) { fn_00ae2704(this, this + 1); } };
struct Fh_tw : Fh {}; struct SG { u32 z[2]; Al* al; u16 mx; }; extern SG sg __asm__("lbl_0141c5d8");
extern "C" { bool fn_00c5f334(T*); void fn_00adfe40(M*); void fn_00adfd88(M*); void fn_00ae2704(Fh*, void*); void fn_00ae268c(Fh*); bool fn_00ac85a8(const char*, Bf*); void fn_00acf114(Nm*, Bf*); void fn_00adea8c(const char*, ...);
static __attribute__((noinline)) Al* fn_00acf1b0(T* a) { Al* r; __asm__("" : "=r"(r) : "r"(a)); stub_any(); return r; } }
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
static inline Fh* pop(Fh** p) { Fh* o = *p; if (likely(o != 0)) { *p = o->nx; o->nx = 0; } return o; }
static inline u32 mxu(u8 a, u8 b) { return a < b ? b : a; }
static inline const u32& mxr(const u32& a, const u32& b) { if (a < b) return b; return a; }
static inline void mxs(u32* a, u8 b) { if (*a < b) *a = b; }
static inline void push(Fh** p, Fh* h) { h->nx = *p; *p = h; }
Fh* f(T* t, u32 fl, const char* path) { Fh* h = 0; if (likely(fn_00c5f334(t))) { fn_00adfe40(&t->m); s8 fresh = false; if (!(0x80 & fl)) h = pop(&t->fr); if (h == 0) { void* q = fn_00acf1b0(t)->v0(88 + sg.mx, 0x10300003, 0, 0); h = likely(q != 0) ? new (q) Fh(1) : 0; fresh = true; } if (h) { Fh_tw* h2 = (Fh_tw*)h; Bf b; h2->n = 0; h2->fl = fl; h2->sz = h2->pos = h2->z2 = 0;  h2->t = t; h->v = nv; if (unlikely(!fn_00ac85a8(path, &b))) { fn_00adea8c("Filehandle path too long or invalid: '%s'\n", path); if (unlikely(fresh)) { fn_00ae268c(h); fn_00acf1b0(t)->v1(h, 0x10300003, 0, 0); } else push(&t->fr, h); h = 0; } else { fn_00acf114(&h->nm, &b); if (unlikely(fresh)) h->fl |= 0x80; t->cnt++; if (t->cnt > t->mx) t->mx = t->cnt; push(&t->hd, h); } } out: fn_00adfd88(&t->m); } return h; }