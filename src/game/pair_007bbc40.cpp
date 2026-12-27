#include "wkc2.h"
struct E { char z[56]; s16 y, a, x, b; char z2[8]; u8 c; char z3[3]; }; struct S { char z[52]; E e[2]; }; extern "C" { void fn_00046278(E*);
extern "C" void fn_007bbc40(S* s) { E* e = s->e; for (int i = 0; i < 2; i++, e++) { fn_00046278(e); e->c = 1; if (i == 0) { e->a = 5; e->b = 5; e->y = 2; e->x = 2; } else if (i == 1) { e->a = 7; e->b = 7; } } } }
