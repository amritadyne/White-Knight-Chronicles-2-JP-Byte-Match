#include "wkc2.h"
struct E { char z[56]; s16 y, a, x, b; char z2[8]; u8 c; char z3[3]; }; struct S { char z[40]; E e[3]; }; extern "C" { void fn_00046278(E*);
extern "C" int fn_0066c814(S* s) { E* e = s->e; for (int i = 0; i < 3; i++, e++) { fn_00046278(e); e->c = 1; if (i == 0) { e->a = 10; e->b = 10; } else if (i == 2) { e->a = 10; e->b = 10; } } return 0; } }
