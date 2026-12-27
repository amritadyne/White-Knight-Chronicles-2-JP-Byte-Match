#include "wkc2.h"
#include "wkc2.h"
struct E { char z[42]; s16 p, z1, q; char z2[8]; s16 y, a, x, b; char z3[8]; u8 on; char z4[3]; }; struct S { char p0[48]; E e[4]; char p1[42962]; u16 n; };

extern "C" void fn_007180e8(S* s) { E* e = s->e; for (int i = 0; i < 2; i++, e++) if (i == 0) { e->a = s->n + 3; e->b = s->n + 3; } }
