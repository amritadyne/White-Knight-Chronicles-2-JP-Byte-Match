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
struct Evt_00ad4280; struct T_00ad4280; struct Op_00ad4280; struct Fh_00ad4280; struct M_00ad4280 { u64 z[5]; };
struct Md_00ad4280 { u32 z0[35];  u32 n; };
struct Nm_00ad4280 {  const char* s;  void* h; }; struct V_00ad4280 {  void* a;  void* b;  void* c;  s64 d;  void* e; void set(const V_00ad4280* p) { { const V_00ad4280& o = *p; a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; } } };
struct Rs_00ad4280 {  int ty;  int er; };
struct Op_00ad4280 { Op_00ad4280* nx; u32 z0;  s64 dl; s8 pr; u8 z1[31];  u32 fl; u32 z2[3]; Rs_00ad4280 r; Nm_00ad4280 nm; V_00ad4280 v;  s64 a112; s64 a120; s64 a128; u8 z3[24]; Fh_00ad4280* a160; u8 z4[44];  int st; };
struct Fh_00ad4280 { u32 z[4]; V_00ad4280 v; Nm_00ad4280 nm; };
typedef void (*Cb)(T_00ad4280*, Md_00ad4280*, int, Evt_00ad4280*);
struct Evt_00ad4280 { u32 z[2]; Op_00ad4280* o; u32 z1;  s64 tm; u32 z2[2]; bool on; Rs_00ad4280* ty;  u32 k;  u32 seq; u32 z3; int* q; Cb cb; T_00ad4280* cx; };
struct T_00ad4280 { u8 z[328]; Md_00ad4280* md; u8 z1[36]; M_00ad4280 m; u8 z3[32];  u32 seq; u8 z2[64];  void* w508;  s64 now; u8 z4[16]; Op_00ad4280* act; u8 z5[8];  volatile u32 cnt; };
extern "C" { void fn_00adfe40(M_00ad4280*); void fn_00adfd88(M_00ad4280*); void fn_00ad8024(T_00ad4280*, Md_00ad4280*, int, Evt_00ad4280*);
static __attribute__((noinline)) bool stub_fn_00ad0428(T_00ad4280* t, Op_00ad4280* o, s8* p, int* c, s64* n, void* x) { bool r; __asm__("" : "=r"(r) : "r"(t), "r"(o), "r"(p), "r"(c), "r"(n), "r"(x)); stub_any(); return r; } }
static inline s64 tb() { s64 t; __asm__ volatile("1: mftb %0; cmpwi 7,%0,0; beq- 7,1b" : "=r"(t) : : "cr7"); return t; }
static inline bool isf(const int* p) { return (u32)(*p - 10) <= 1 || *p == 6 || *p == 7 || *p == 17; }
static inline bool isz(const Op_00ad4280* o) { return isf(&o->r.ty) && o->a128 == 0; }
static inline void cp(Nm_00ad4280* d, const Nm_00ad4280* n) { u32 s = (u32)n->s; u32 r = 0; if (*(const u8*)s != 0) r = s; d->h = n->h; d->s = (const char*)r; }
struct Lh_00ad4280 { Op_00ad4280* h; void ps(Op_00ad4280* o) { if (likely(o != 0)) { o->nx = h; h = o; } } void pt(Op_00ad4280* o) { u32 x = (u32)o; if (likely(x != 0)) { o->nx = h; h = o; } } };
static inline void pu(Op_00ad4280** p, void* v) { if (likely(v != 0)) { Op_00ad4280* o = (Op_00ad4280*)v; o->nx = *p; *p = o; } }
static inline void pw(Op_00ad4280** p, Op_00ad4280* const& o) { if (likely(o != 0)) { *p = o; o->nx = *p; } }
static inline void px(Op_00ad4280** p, u32 v) { if (likely(v != 0)) { Op_00ad4280* o = (Op_00ad4280*)v; o->nx = *p; *p = o; } }
static inline void tr(Op_00ad4280* o) { if (o->st == 10) { Fh_00ad4280* h = o->a160; if (h) { o->st = 11; o->r.ty = 13; cp(&o->nm, &h->nm); o->v.set(&h->v); } } }
static inline void ph(T_00ad4280* t, Op_00ad4280* o) { if (likely(o != 0)) { o->nx = t->act; t->act = o; } }
static inline bool i2(Rs_00ad4280* r) { return isf(&r->ty); }
static inline bool i3(const Op_00ad4280* o) { return isf(&o->r.ty) && o->a128 == 0; }
static inline bool ez(const Evt_00ad4280* e) { return isf(&e->ty->ty) && e->o->a128 == 0; }
static inline bool tc(Op_00ad4280* o) { tr(o); return o->st == 11; }
static inline void pn(Op_00ad4280** p, Op_00ad4280** o) { if (likely(o != 0)) { *o = *p; *p = (Op_00ad4280*)o; } }
static inline void pp(Op_00ad4280** p, Op_00ad4280* o) { Op_00ad4280* n = o ? (Op_00ad4280*)&o->nx : 0; if (likely(n != 0)) { n->nx = *p; *p = o; } }
static inline void pp2(T_00ad4280* t, Op_00ad4280* o) { Op_00ad4280* n = o ? (Op_00ad4280*)&o->nx : 0; if (likely(n != 0)) { n->nx = t->act; t->act = o; } }
static inline bool gc(const Op_00ad4280* o) { return (o->fl & 0x200) != 0; }

static inline void push(Op_00ad4280** p, Op_00ad4280* o) { if (likely(o != 0)) { o->nx = *p; *p = o; } }
struct Op_tw_00ad4280 : Op_00ad4280 {}; struct T_tw_00ad4280 : T_00ad4280 {}; struct Rs_tw_00ad4280 : Rs_00ad4280 {}; struct Op_t3_00ad4280 : Op_00ad4280 {};
static inline void q6(Op_00ad4280** p, void* v, Op_00ad4280* w) { if (likely(v != 0)) { w->nx = *p; *p = (Op_00ad4280*)v; } }
static inline void q7(Op_00ad4280** p, u32 v, Op_00ad4280* w) { if (likely(v != 0)) { w->nx = *p; *p = (Op_00ad4280*)v; } }
static inline void q8(Op_00ad4280** p, Op_t3_00ad4280* v, Op_00ad4280* w) { if (likely(v != 0)) { w->nx = *p; *p = v; } }
static inline void q9(Op_00ad4280** p, void* v) { if (likely(v != 0)) { ((Op_00ad4280*)v)->nx = *p; *p = (Op_00ad4280*)v; } }
static inline void qa(Op_00ad4280** p, Op_t3_00ad4280* v) { if (likely(v != 0)) { ((Op_00ad4280*)v)->nx = *p; *p = v; } }

static inline void q1(Op_00ad4280** p, Op_tw_00ad4280* o) { if (likely(o != 0)) { ((Op_00ad4280*)o)->nx = *p; *p = o; } }
static inline void q2(Op_00ad4280** p, Op_00ad4280* o) { if (likely(o != 0)) { ((Op_tw_00ad4280*)o)->nx = *p; *p = o; } }
static inline void q3(Op_00ad4280** p, Op_tw_00ad4280* o, Op_00ad4280* w) { if (likely(o != 0)) { w->nx = *p; *p = o; } }
static inline void q4(Op_00ad4280** p, Op_00ad4280* o, Op_tw_00ad4280* w) { if (likely(o != 0)) { w->nx = *p; *p = o; } }
void f_00ad4280(T_00ad4280* t, Op_00ad4280* o, Evt_00ad4280* e) { Op_tw_00ad4280* o2 = (Op_tw_00ad4280*)o; T_tw_00ad4280* t2 = (T_tw_00ad4280*)t; Op_t3_00ad4280* o3 = (Op_t3_00ad4280*)o2; s64 n = tb(); if (t->now < n) t->now = n; stub_fn_00ad0428(t, o, 0, 0, &t->now, t->w508); 
Rs_00ad4280* r = &o2->r; e->ty = r; ((Rs_tw_00ad4280*)r)->er = 0x80010701; e->o = o; fn_00bc80a0(e->q, 0, t->md->n * 4); bool c = (o2->fl & 0x200) != 0; bool z = isf(&o->r.ty) && o->a128 == 0; e->cx = t; e->cb = fn_00ad8024; q6(&t->act, o, o); if (unlikely(c)) { if (o->st == 10) { Fh_00ad4280* h = o->a160; if (h) { o->st = 11; o->r.ty = 13; cp(&o->nm, &h->nm); o->v.set(&h->v); } } if (o->st == 11) c = false; } if (likely(!c && !z)) { add(&t->cnt, 1); M_00ad4280* m = &t->m; fn_00adfe40(m); e->seq = t->seq++; e->on = true; e->tm = tb(); fn_00adfd88(m); } else if (unlikely(z)) { e->ty->er = 0; e->cb(t, t->md, 2, e); e->cb(t, t->md, 3, e); } else { e->ty->er = 0x80010708; e->cb(t, t->md, 3, e); } }
// as ._Z10f_00ad4280P10T_00ad4280P11Op_00ad4280P12Evt_00ad4280 00ad4280
