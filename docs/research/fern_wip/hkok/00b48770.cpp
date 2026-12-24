extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b7c474(void*, void*, void*); void fn_00bcdfa0(void*, u32, u32); }
struct Cx { u32 *b, *e, *c; int (*cb)(Cx*, u32); };
static inline void w(Cx* c, u32 m, u32 v) { if (c->c + 2 > c->e) { if (c->cb(c, 2) != 0) return; } u32* q = c->c; q[0] = m; q[1] = v; c->c += 2; }
struct R { int x[2]; u32 f8; int y; u32 f16; int z; u32 f24; int w; unsigned long long f32; }; struct K { int x[3]; u32 f12; }; struct A { int x[5]; Cx* c; }; struct M { char x[92]; A* a; char y[16]; unsigned long long f112; K* k; };
struct V { int x[4]; R* r; }; struct U { int x; M* m; }; struct T { int x[2]; V* v; };
void f(T* t, U* u) { M* m = u->m; R* r = t->v->r; bool ch = false; if (m->k->f12 != r->f24) { fn_00b7c474(m, m->a, r); r->f24 = m->k->f12; ch = true; } if (m->f112 != r->f32) { fn_00bcdfa0(m->a->c, r->f8, r->f16); m->f112 = r->f32; } else if (ch) { w(m->a->c, 0x408e4, r->f16 | 1); } }
// as ._Z1fP1TP1U 00b48770
