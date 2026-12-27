#include "wkc2.h"
#include "wkc2.h"
struct X5 { char p0[4292]; int st; char p1[88]; int a, b; };
struct C6 { char z[144]; X5* x; }; extern C6* g_014fae3c; struct S { char p0[272]; int m; char p1[4004]; int k; };
extern "C" void fn_00bc8c50(int*, int);
extern "C" int fn_008df214(S* s) { bool b = false; X5* x = g_014fae3c->x; if (x && x->st == 2) b = x->a == 4 || x->b == 4; if (s->k == 2 && !b) fn_00bc8c50(&s->m, -1); return 0; }
