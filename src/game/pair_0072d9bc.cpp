#include "wkc2.h"
struct E { s16 p, q; char z[52]; s16 y, a, x, b; char z2[8]; u8 c; char z3[3]; }; struct S { char z[40]; E e[2]; char z1[74]; s16 h; }; extern "C" { void fn_00046278(E*);
extern "C" void fn_0072d9bc(S* s) { E* e = s->e; for (int i = 0; i < 2; i++, e++) { fn_00046278(e); e->c = 1; if (i == 0) { e->y = 0; e->x = 0; e->a = 1; e->b = 1; } else if (i == 1) { e->y = 0; e->a = 2; e->x = 0; e->b = 2; e->q = s->h; } } } }
