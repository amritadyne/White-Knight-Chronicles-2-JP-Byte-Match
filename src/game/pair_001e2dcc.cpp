#include "wkc2.h"
struct SV { int t, v; }; struct Q { char z[164]; float f; }; struct P { Q* q; }; struct Y { char z[24]; float f; char z1[16]; u32 a : 1; u32 b : 31; }; struct X { char z[40]; P* p; char z1[16]; Y* y; };
extern "C" { extern X* g_014dc254; float fn_00041b94(SV*); int fn_00041b4c(SV*); }
extern "C" int fn_001e2dcc(SV* a, int n) { if (n != 1) return 1; float f = a->t == 2 ? fn_00041b94(a) : (float)fn_00041b4c(a); X* x = g_014dc254; P* p = x->p; if (p) { Q* q = p->q; if (q) q->f = f; } Y* y = x->y; y->f = f; y->a = 1; return 0; }
