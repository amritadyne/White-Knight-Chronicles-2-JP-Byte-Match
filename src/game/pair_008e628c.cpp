#include "wkc2.h"
#include "wkc2.h"
struct R { int a, b, c, d; }; struct U { char z[404]; void* q; }; struct A { char z[272]; U u; }; struct S { char z[40]; A* a; char z1[92]; u16 b; char z2[826]; float f; u16 k; }; extern "C" { float fn_00bc96a0(U*, void*, R*); void fn_00bc8110(U*, void*, int, int, bool); }
extern "C" void fn_008e628c(S* s) { U* u = &s->a->u; if (u) { void* q = u->q; R r; r.d = 6; r.a = 42; r.b = s->k; r.c = s->b; s->f = fn_00bc96a0(u, q, &r); bool b = s->b > 6; fn_00bc8110(u, q, 42, 1, b); fn_00bc8110(u, q, 41, 1, b); fn_00bc8110(u, q, 38, 1, b); } }
