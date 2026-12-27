#include "wkc2.h"
#include "wkc2.h"
struct H16 { u16 v[16]; }; struct B64 { u8 v[64]; }; struct B128 { u8 v[128]; }; struct B256 { u8 v[256]; }; struct H8 { u16 v[8]; }; struct R { H16 a; B64 b; B128 c; B256 d, e; H16 f; B64 g; B128 h; B256 i, j; H8 k; }; template<class T> static inline void cp(T* d, const T* s) { __builtin_memcpy(d, s, sizeof(T)); }
enum E3 { F0, F1 }; enum E4 { G0, G1, G2 = -1 };struct P { char z[16320]; R r; }; struct Q { char z[3740]; R r[2]; char on[8]; }; struct S { int z; P* p; Q* q; }; 
extern "C" int fn_003d6204(S* s, int k) { u32 r = 0; if (s->q->on[k] != 0) { cp(&s->p->r.a, &s->q->r[k].a); cp(&s->p->r.b, &s->q->r[k].b); cp(&s->p->r.c, &s->q->r[k].c); cp(&s->p->r.d, &s->q->r[k].d); cp(&s->p->r.e, &s->q->r[k].e); cp(&s->p->r.f, &s->q->r[k].f); cp(&s->p->r.g, &s->q->r[k].g); cp(&s->p->r.h, &s->q->r[k].h); cp(&s->p->r.i, &s->q->r[k].i); cp(&s->p->r.j, &s->q->r[k].j); cp(&s->p->r.k, &s->q->r[k].k); s->q->on[k] = 0; r = 1; } return r; }
