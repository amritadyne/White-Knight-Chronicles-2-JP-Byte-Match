#include "wkc2.h"
struct E { E() {} u16 p, q; char z[52]; u16 y, a, x, b; char z2[8]; u8 c; bool z3[3]; }; struct S { char z[44]; E e[5]; char y[46792]; u16 n; }; extern "C" { u32 fn_00046278(E*);
extern "C" void fn_00745104(S* s) { E* e = s->e; for (int i = 0; i < 5; i++, ++e) { fn_00046278(e); if (i == 0) { e->c = 1; e->y = 1; e->x = 1; } else if (i == 1) { e->c = 1; e->a = 4; e->b = 4; } else if (i == 4) { e->a = s->n; e->c = 1; e->b = s->n; } } } }
