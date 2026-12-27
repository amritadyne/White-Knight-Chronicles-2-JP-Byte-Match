#include "wkc2.h"
#include "wkc2.h"
struct R { int z, a, b; }; struct S { u8 p0[280]; int m; char p1[4048]; int on; char p2[12]; int t[3]; };
extern "C" R* fn_00043548(int*, int);
extern "C" int fn_00802ad4(S* s) { bool v = 1; if (!s->on) return v; for (int i = 0; 3 > i; i++) { R* r = fn_00043548(&s->m, s->t[i]); if (r && r->a && r->b != 1) { v = 0; break; } } return v; }
