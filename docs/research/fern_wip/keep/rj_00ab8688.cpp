#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
#include <ppu_intrinsics.h>
static inline u32 ld(volatile u32* p) { u32 v = *p; __isync(); return v; }
static inline bool cas(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }
static inline u32 casr(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }
static inline int casi(volatile u32* p, u32 o, u32 n) { do { u32 r = __lwarx(p); if (r != o) return (int)r; } while (!__stwcx(p, n)); return (int)o; }
static inline void add(volatile u32* p, int d) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o + d))); }
static inline void orf(volatile u32* p, u32 f) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o | f))); }
extern "C" void stub_any();

struct Nm { const char* s; void* h; }; struct V { u32 a; void* b; void* c; s64 d; u32 e; }; extern V nv __asm__("lbl_0153d210");
extern "C" { u32 fn_00aceee0(const char*); void fn_00adecdc(void*); void fn_00adec30(void*); void fn_00ac7a50(char*, const char*, u32); }
struct Nm2 : Nm { void sq(const Nm& q) { s = q.s; h = q.h; } void sr(const Nm& q) { const char* a = q.s; void* b = q.h; s = a; h = b; } void set(const char* q) { s = q; h = (void*)fn_00aceee0(q); } Nm2() { s = 0; h = (void*)fn_00aceee0(0); } }; struct V2 : V { V2() { *(V*)this = nv; } void set(const V* p) { a = p->a; b = p->b; c = p->c; d = p->d; e = p->e; } };
struct R { int ty; int er; Nm2 nm; V2 v; s64 a, b, c, d; const char* p; u16 k; }; struct Ev; struct Md { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(Ev*); u32 z4; u32 id; u32 z[13]; Md* nx; };
static inline void sn(Nm* n, const char* s) { n->s = s; n->h = (void*)fn_00aceee0(s); } static inline void sn2(Nm* n, const char* s) { void* h = (void*)fn_00aceee0(s); n->s = s; n->h = h; } struct Op;
struct T_l { u64 a[4]; }; struct K { u32 z[8]; }; struct T { u32 z[38]; T_l lk; }; struct X { char s[256]; s64 a, b; }; static inline void sab(R* r, s64 a, s64 b) { r->a = a; r->c = b; } static inline void sac(R* r, s64 a, s64 b) { r->c = b; r->a = a; } static inline void sab(R* r, const X* x) { r->a = x->a; r->c = x->b; }
extern "C" { int fn_00ab70b8(T*, R*); bool fn_00ab6f58(T*, R*, int, K*); int fn_00ab72c0(T*, K*); }

int f(T* t, const X* x) {  R r = { 0 }; r.v.set(&nv); r.ty = 10;  sn(&r.nm, x->s); r.a = x->a; r.c = x->b;  fn_00adecdc(&t->lk); int n = fn_00ab70b8(t, &r); bool ok = true; K k; for (int i = 0; i < n; i++) { fn_00ab6f58(t, &r, i, &k); if (fn_00ab72c0(t, &k) == -1) { ok = false; break; } } fn_00adec30(&t->lk); return ok; }
// as ._Z1f 0