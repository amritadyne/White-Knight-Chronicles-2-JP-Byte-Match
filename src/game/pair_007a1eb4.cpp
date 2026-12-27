#include "wkc2.h"
#include "wkc2.h"
struct E { s16 z; s16 k; char z0[52]; s16 y, a, x, b; char z2[8]; u8 c; char z3[3]; }; struct S { char z[540]; E e[6]; }; extern "C" void fn_00046278(E*);
extern "C" void fn_007a1eb4(S* s) { E* e = s->e; for (int i = 0; i < 6; i++, e++) { fn_00046278(e); if (i == 1) { e->y = 1; e->x = 1; } else if (i >= 2 && i <= 4) { e->c = 1; e->a = 2; e->b = 2; } else if (i == 0) { e->c = 1; e->y = 2; e->x = 2; } } }
