#include "wkc2.h"
struct E { E() {} signed char z[56]; s16 y, a, x, b; char z2[8]; bool c; char z3[3]; }; struct S { char z[40]; E e[2]; char z1[28]; s16 w; };
extern "C" { void fn_00bc8090(E*);
extern "C" int fn_00851050(S* s) { E* e = s->e; for (int i = 0; 2 > i; i++, e++) { fn_00bc8090(e); if (i == 0) { e->y = 2; e->c = 0; e->a = s->w; e->x = 2; e->b = s->w;} else if (1 == i) { e->c = 0; e->y = 2; e->a = 2; e->x = 2; e->b = 2; } } } }
