extern "C" void stub_any();
#include "wkc2.h"
typedef vector float vf;
struct M_00b65e3c { int x[12]; vf a, b, c; }; struct W_00b65e3c { int z; u32 n; M_00b65e3c** v; }; struct A_00b65e3c { int x[4]; W_00b65e3c w; }; struct V3_00b65e3c { vf a, b, c; }; struct T_00b65e3c { int x[6]; int k; V3_00b65e3c* o; int y[7]; A_00b65e3c* a; };
void f_00b65e3c(T_00b65e3c* t) { V3_00b65e3c* o = t->o; A_00b65e3c* a = t->a; int k = t->k; if (k == a->w.n) { M_00b65e3c** i = a->w.v; W_00b65e3c* w = &a->w; M_00b65e3c** e = w->v + w->n; while (i != e) { M_00b65e3c* m = *i; o->c = m->b; o->a = m->a; o->b = m->c; i++; o++; } } }
// as ._Z10f_00b65e3cP10T_00b65e3c 00b65e3c
