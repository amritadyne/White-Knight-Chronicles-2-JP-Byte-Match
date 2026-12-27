#include "wkc2.h"

extern "C" { int fn_00041b4c(void*); void* fn_00041bd0(void*); void* fn_0037a3c4(void*, int); struct V { int t, v; }; struct E { u16 a, b; void* s; }; struct R { char p[12]; E* e; char q[4]; }; struct G { int n; char p[72]; void* h; int c; int z; R* r; }; extern G* g_0047b170_0; }
extern "C" struct G_ { int n; char p[72]; void* h; int ok; int cur; R* r; }; extern "C" int fn_0047b170(V* a) { G_*& g = *(G_**)&g_0047b170_0; if (!g->h) return 0; if (!g->r) return 0; if (!g->ok) return 0; if (!fn_0037a3c4(g->h, 1)) return 0; E* e = &g->r[g->cur].e[g->n]; int x = fn_00041b4c(a++); int y = fn_00041b4c(a++); void* z = fn_00041bd0(a); e->s = z; e->b = y; e->a = x; g->n++; return 1; }

