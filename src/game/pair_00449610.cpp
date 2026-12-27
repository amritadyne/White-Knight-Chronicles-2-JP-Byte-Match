#include "wkc2.h"
struct Q { char p[56]; u8 on; char q[3]; }; struct E { int z; Q* q; int y; }; struct L { int i; E* e; int z[2]; }; struct G { int z; u16 k; u16 k2; u8 f; char p[43]; L a, b; }; extern G* g_00449610_0;
extern "C" int fn_00449610() { G* g = g_00449610_0; E* e; if (g->f) e = &g->b.e[g->b.i]; else e = &g->a.e[g->a.i]; if (!e->q) return 0; e->q[g->k].on = 1; return 1; }
