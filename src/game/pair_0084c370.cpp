#include "wkc2.h"
struct L { int a, b, c, d, e, f; }; struct O { char p[4392]; int k; }; struct S { char p[36]; O* o; char q[244]; int a, z1, b, z2, c, z3, d, z4, e, z5, f; char r[620]; u32 y : 10, x : 1, w : 21; }; extern "C" u8 fn_0083e6b8(void*, void*, int, int); 
extern "C" u8 fn_0084c370(S* s) { O* o = s->o; if (o->k == 4) { L l; l.a = s->a; l.b = s->b; l.c = s->c; l.d = s->d; l.e = s->e; l.f = s->f; return fn_0083e6b8(o, &l, 6, !s->x); } return 0; }
