#include "wkc2.h"
struct R { int a, b, c, d; }; struct U { char z[404]; void* q; }; struct S { char z[98]; s16 a; s16 z1; s16 b; char z2[172]; float f; }; extern "C" { float fn_00bc96a0(U*, void*, R*); void fn_00bc8110(U*, void*, int, int, bool); }
extern "C" int fn_008cb4e0(S* s, U* u) { if (!u) return 0; { void* q = u->q; R r; r.a = 117; r.b = 316; r.c = s->b; r.d = s->a; s->f = fn_00bc96a0(u, q, &r); bool b = r.c > r.d; fn_00bc8110(u, q, 117, 1, b); fn_00bc8110(u, q, 116, 1, b); } return 1; }
