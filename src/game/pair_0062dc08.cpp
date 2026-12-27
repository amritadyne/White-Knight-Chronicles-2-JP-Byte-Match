#include "wkc2.h"
struct E { E() {} u16 p, q; char z[52]; u16 y, a, x, b; char z2[8]; u8 c; bool z3[3]; }; struct S { char z[40]; E e[3]; }; extern "C" { u32 fn_00046278(E*);
extern "C" int fn_0062dc08(S* s) { E* e = s->e; for (int i = 0; i < 3; i++, ++e) { fn_00046278(e); e->c = 1; if (!i) { e->a = 3; e->b = 3; e->y = 3; e->x = 3; e->p = 1; e->q = 1;} else if (i == 1) { e->y = 2; e->x = 2; } else  if (2 == i) { e->a = 2; e->b = 2; } } return 0; } }
