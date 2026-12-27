#include "wkc2.h"
struct U { int z[6]; }; struct E { int z[2]; U* q; int y; u32 a : 16, x : 4, b : 12; }; struct G { char p[2884]; U* u; char q[28]; E* t; u16 z; u16 n; }; extern G* g_00428214_0; extern "C" int fn_00041b4c(void*);
extern "C" int fn_00428214(void* s, int k) { int i = fn_00041b4c(s); G* g = g_00428214_0; E* e = &g->t[g->n]; e->x = k; e->q = &g->u[i]; return 1; }
