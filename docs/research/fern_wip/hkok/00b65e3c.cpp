extern "C" void stub_any();
#include "wkc2.h"
typedef vector float vf;
struct M { int x[12]; vf a, b, c; }; struct W { int z; u32 n; M** v; }; struct A { int x[4]; W w; }; struct V3 { vf a, b, c; }; struct T { int x[6]; int k; V3* o; int y[7]; A* a; };
void f(T* t) { V3* o = t->o; A* a = t->a; int k = t->k; if (k == a->w.n) { M** i = a->w.v; W* w = &a->w; M** e = w->v + w->n; while (i != e) { M* m = *i; o->c = m->b; o->a = m->a; o->b = m->c; i++; o++; } } }
// as ._Z1fP1T 00b65e3c
