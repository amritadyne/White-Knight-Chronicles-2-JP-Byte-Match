#include "wkc2.h"
#include "wkc2.h"
struct E { s16 z; s16 k; char z0[52]; s16 y, a, x, b; char z2[8]; u8 c; char z3[3]; }; struct S { char z[40]; E e[4]; }; extern "C" void fn_00046278(E*);
extern "C" void fn_0078d920(S* s) { E* e = s->e; for (int i = 0; i < 4; i++, e++) { fn_00046278(e); e->c = 1; if (i == 1) { e->y = 1; e->x = 1; } else if (i == 2) { e->a = 7; e->b = 7; } else if (i == 3) { e->y = 2; e->x = 2; } } }
