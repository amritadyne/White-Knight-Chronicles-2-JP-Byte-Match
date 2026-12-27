#include "wkc2.h"
extern "C" void stub_any();
extern "C" void* fn_00bc3790(void*, const void*);
#include "wkc2_ref.h"
struct G { char p[300]; Res r; }; extern "C" G* g_014e17a8;
struct A { char p[248]; char a[32]; char b[32]; Res x, y; };
extern "C" void fn_002abd18(A* t) { G* g = g_014e17a8; if (!g) return; Res m; { Res q(g->r); m = q; } if (m.p) { void* a = fn_00bc3790(m.p, t->a); void* b = fn_00bc3790(m.p, t->b); t->x = Res(a); t->y = Res(b); } }
