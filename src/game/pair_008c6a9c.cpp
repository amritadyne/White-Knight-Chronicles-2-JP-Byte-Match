#include "wkc2.h"
struct R { int a, b, c, d; }; struct U { char z[404]; void* q; }; struct S { char z[98]; s16 a; s16 z1; s16 b; char z2[348]; float f; }; extern "C" { float fn_00bc96a0(U*, void*, R*); void fn_00bc8110(U*, void*, int, int, bool); }
extern "C" int fn_008c6a9c(S* s, U* u) { if (!u) return 0; { void* q = u->q; R r; r.a = 145; r.b = 322; r.c = s->b; r.d = s->a; s->f = fn_00bc96a0(u, q, &r); bool b = r.d < r.c; fn_00bc8110(u, q, 145, 1, b); fn_00bc8110(u, q, 144, 1, b); } return 1; }
