extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
static inline u32 ld(volatile u32* p) { u32 v = *p; __isync(); return v; }
static inline bool cas(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }
static inline u32 casr(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }
static inline int casi(volatile u32* p, u32 o, u32 n) { do { u32 r = __lwarx(p); if (r != o) return (int)r; } while (!__stwcx(p, n)); return (int)o; }
static inline void add(volatile u32* p, int d) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o + d))); }
static inline void orf(volatile u32* p, u32 f) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o | f))); }
extern "C" void* fn_00bc80a0(void*, int, u32);
struct Evt; struct T; struct Op; struct Fh; struct M { u64 z[5]; };
struct Md { u32 z0[35];  u32 n; };
struct Nm {  const char* s;  void* h; }; struct V {  void* a;  void* b;  void* c;  s64 d;  void* e; void set(const V* p) { { const V& o = *p; a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; } } };
struct Rs {  int ty;  int er; };
struct Op { Op* nx; u32 z0;  s64 dl; s8 pr; u8 z1[31];  u32 fl; u32 z2[3]; Rs r; Nm nm; V v;  s64 a112; s64 a120; s64 a128; u8 z3[24]; Fh* a160; u8 z4[44];  int st; };
struct Fh { u32 z[4]; V v; Nm nm; };
typedef void (*Cb)(T*, Md*, int, Evt*);
struct Evt { u32 z[2]; Op* o; u32 z1;  s64 tm; u32 z2[2]; bool on; Rs* ty;  u32 k;  u32 seq; u32 z3; int* q; Cb cb; T* cx; };
struct T { u8 z[328]; Md* md; u8 z1[36]; M m; u8 z3[32];  u32 seq; u8 z2[64];  void* w508;  s64 now; u8 z4[16]; Op* act; u8 z5[8];  volatile u32 cnt; };
extern "C" { void fn_00adfe40(M*); void fn_00adfd88(M*); void fn_00ad8024(T*, Md*, int, Evt*);
static __attribute__((noinline)) bool fn_00ad0428(T* t, Op* o, s8* p, int* c, s64* n, void* x) { bool r; __asm__("" : "=r"(r) : "r"(t), "r"(o), "r"(p), "r"(c), "r"(n), "r"(x)); stub_any(); return r; } }
static inline s64 tb() { s64 t; __asm__ volatile("1: mftb %0; cmpwi 7,%0,0; beq- 7,1b" : "=r"(t) : : "cr7"); return t; }
static inline bool isf(const int* p) { return (u32)(*p - 10) <= 1 || *p == 6 || *p == 7 || *p == 17; }
static inline bool isz(const Op* o) { return isf(&o->r.ty) && o->a128 == 0; }
static inline void cp(Nm* d, const Nm* n) { u32 s = (u32)n->s; u32 r = 0; if (*(const u8*)s != 0) r = s; d->h = n->h; d->s = (const char*)r; }
struct Lh { Op* h; void ps(Op* o) { if (likely(o != 0)) { o->nx = h; h = o; } } void pt(Op* o) { u32 x = (u32)o; if (likely(x != 0)) { o->nx = h; h = o; } } };
static inline void pu(Op** p, void* v) { if (likely(v != 0)) { Op* o = (Op*)v; o->nx = *p; *p = o; } }
static inline void pw(Op** p, Op* const& o) { if (likely(o != 0)) { *p = o; o->nx = *p; } }
static inline void px(Op** p, u32 v) { if (likely(v != 0)) { Op* o = (Op*)v; o->nx = *p; *p = o; } }
static inline void tr(Op* o) { if (o->st == 10) { Fh* h = o->a160; if (h) { o->st = 11; o->r.ty = 13; cp(&o->nm, &h->nm); o->v.set(&h->v); } } }
static inline void ph(T* t, Op* o) { if (likely(o != 0)) { o->nx = t->act; t->act = o; } }
static inline bool i2(Rs* r) { return isf(&r->ty); }
static inline bool i3(const Op* o) { return isf(&o->r.ty) && o->a128 == 0; }
static inline bool ez(const Evt* e) { return isf(&e->ty->ty) && e->o->a128 == 0; }
static inline bool tc(Op* o) { tr(o); return o->st == 11; }
static inline void pn(Op** p, Op** o) { if (likely(o != 0)) { *o = *p; *p = (Op*)o; } }
static inline void pp(Op** p, Op* o) { Op* n = o ? (Op*)&o->nx : 0; if (likely(n != 0)) { n->nx = *p; *p = o; } }
static inline void pp2(T* t, Op* o) { Op* n = o ? (Op*)&o->nx : 0; if (likely(n != 0)) { n->nx = t->act; t->act = o; } }
static inline bool gc(const Op* o) { return (o->fl & 0x200) != 0; }

static inline void push(Op** p, Op* o) { if (likely(o != 0)) { o->nx = *p; *p = o; } }
struct Op_tw : Op {}; struct T_tw : T {}; struct Rs_tw : Rs {}; struct Op_t3 : Op {};
static inline void q6(Op** p, void* v, Op* w) { if (likely(v != 0)) { w->nx = *p; *p = (Op*)v; } }
static inline void q7(Op** p, u32 v, Op* w) { if (likely(v != 0)) { w->nx = *p; *p = (Op*)v; } }
static inline void q8(Op** p, Op_t3* v, Op* w) { if (likely(v != 0)) { w->nx = *p; *p = v; } }
static inline void q9(Op** p, void* v) { if (likely(v != 0)) { ((Op*)v)->nx = *p; *p = (Op*)v; } }
static inline void qa(Op** p, Op_t3* v) { if (likely(v != 0)) { ((Op*)v)->nx = *p; *p = v; } }

static inline void q1(Op** p, Op_tw* o) { if (likely(o != 0)) { ((Op*)o)->nx = *p; *p = o; } }
static inline void q2(Op** p, Op* o) { if (likely(o != 0)) { ((Op_tw*)o)->nx = *p; *p = o; } }
static inline void q3(Op** p, Op_tw* o, Op* w) { if (likely(o != 0)) { w->nx = *p; *p = o; } }
static inline void q4(Op** p, Op* o, Op_tw* w) { if (likely(o != 0)) { w->nx = *p; *p = o; } }
void f(T* t, Op* o, Evt* e) { Op_tw* o2 = (Op_tw*)o; T_tw* t2 = (T_tw*)t; Op_t3* o3 = (Op_t3*)o2; s64 n = tb(); if (t->now < n) t->now = n; fn_00ad0428(t, o, 0, 0, &t->now, t->w508); 
Rs* r = &o2->r; e->ty = r; ((Rs_tw*)r)->er = 0x80010701; e->o = o; fn_00bc80a0(e->q, 0, t->md->n * 4); bool c = (o2->fl & 0x200) != 0; bool z = isf(&o->r.ty) && o->a128 == 0; e->cx = t; e->cb = fn_00ad8024; q6(&t->act, o, o); if (unlikely(c)) { if (o->st == 10) { Fh* h = o->a160; if (h) { o->st = 11; o->r.ty = 13; cp(&o->nm, &h->nm); o->v.set(&h->v); } } if (o->st == 11) c = false; } if (likely(!c && !z)) { add(&t->cnt, 1); M* m = &t->m; fn_00adfe40(m); e->seq = t->seq++; e->on = true; e->tm = tb(); fn_00adfd88(m); } else if (unlikely(z)) { e->ty->er = 0; e->cb(t, t->md, 2, e); e->cb(t, t->md, 3, e); } else { e->ty->er = 0x80010708; e->cb(t, t->md, 3, e); } }
// as ._Z1fP1TP2OpP3Evt 00ad4280
