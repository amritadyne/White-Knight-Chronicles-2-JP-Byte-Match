#include "wkc2.h"
struct E { char p[48]; int k; u16 m, n; char q[24]; }; struct A { int i; E* e; int z[2]; }; struct G { char p[8]; u8 f; char q[11]; A a, b; };
extern G* g_014faad8; 
extern "C" int fn_0044946c() { G* g = g_014faad8; E* e; if (g->f) e = &g->b.e[g->b.i]; else e = &g->a.e[g->a.i]; if (e->k) { if (e->m > e->n) e->n++; } return 1; }
