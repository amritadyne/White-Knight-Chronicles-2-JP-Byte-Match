#include "wkc2.h"
struct E { char z[56]; s16 y, a, x, b; char z2[8]; bool c; char z3[3]; }; struct S { char z[44]; E e[2]; char z1[28]; s16 w; };
extern "C" { void fn_00046278(E*);
extern "C" void fn_00702fc8(S* s) { E* e = s->e; for (int i = 0; i < 2; i++, e++) { fn_00046278(e); if (i == 0) { e->a = 2; e->c = 0; e->b = 2; } else if (i == 1) { e->c = 0; e->y = 2; e->a = 2; e->x = 2; e->b = 2; } } } }
