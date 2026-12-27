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

struct Nm { const char* s; int h; }; struct V { int a; int b; void* c; s64 d; void* e; }; extern V nv __asm__("lbl_0153d210");
extern "C" { u32 fn_00aceee0(const char*); void fn_00adecdc(void*); void fn_00adec30(void*); void fn_00ac7a50(char*, const char*, u32); }
struct Nm2 : Nm { void sq(const Nm& q) { s = q.s; h = q.h; } void sr(const Nm& q) { const char* a = q.s; int b = q.h; s = a; h = b; } void set(const char* q) { s = q; h = (int)fn_00aceee0(q); } Nm2() { s = 0; h = (int)fn_00aceee0(0); } }; struct V2 : V { V2() { *(V*)this = nv; } void set(const V* p) { a = p->a; b = p->b; c = p->c; d = p->d; e = p->e; } };
struct R { int ty; int er; Nm2 nm; V2 v; s64 a, b, c, d; const char* p; u16 k; }; struct Ev; struct Md { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(Ev*); u32 z4; u32 id; u32 z[13]; Md* nx; };
static inline void sn(Nm* n, const char* s) { n->s = s; n->h = (int)fn_00aceee0(s); } static inline void sn2(Nm* n, const char* s) { int h = (int)fn_00aceee0(s); n->s = s; n->h = h; } struct Op;
struct Md_ { int ty, er; Nm nm; void* a16; void* a20; }; struct Op { u32 z[9]; Md_* m; u16 fl; };
struct Nx { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(Op*); }; struct T { u32 z[16]; Nx* n; u32 z1[21]; u32 lk; u32 z2[542]; int cnt; };
struct T_tw : T {}; struct Op_tw : Op {}; struct Md_tw : Md_ {}; static inline void cq(Nm* d, const Nm* s) { d->s = s->s; d->h = s->h; } static inline void cn(Nm* d, const Nm* s) { const char* a = s->s; d->h = s->h; d->s = a; }
static inline void d1(T* t, Op* o) { Md_* m = o->m; if (unlikely(m->ty == 16) && !unlikely(m->a16 != 0) && m->a20 == (void*)t) { m->er = 0; } else { if (likely(t->n != 0)) t->n->v5(o); } }
static inline void d2(T* t, Op* o) { Md_* m = o->m; if (unlikely(m->ty == 16) && likely(m->a16 == 0) && m->a20 == (void*)t) m->er = 0; else if (likely(t->n != 0)) t->n->v5(o); }
static inline void d3(T* t, Op* o) { Md_* m = o->m; if (unlikely(m->ty == 16) && likely(m->a16 == 0) && m->a20 == (void*)t) { m->er = 0; return; } if (likely(t->n != 0)) t->n->v5(o); }

void f(T* t, Op* o) { T_tw* t2 = (T_tw*)t; T* t3 = t2; Md_* m = o->m; o->fl |= 1; if (!m->a16) { R r = { 0 }; r.v.set(&nv); r.ty = 8; r.v.set(&nv); cn(&r.nm, &m->nm); o->m = (Md_*)&r; r.v.set(&nv); fn_00adecdc(&t->lk); int n = t->cnt; for (int i = 0; i <= n; i++) d2(t3, o); o->m = m; fn_00adec30(&t->lk); } d2(t3, o); }
// as ._Z1f 0