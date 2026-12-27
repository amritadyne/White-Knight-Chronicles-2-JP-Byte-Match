#include "wkc2.h"
struct E { char z[58]; s16 a; char z1[2]; s16 b; char z2[8]; u8 c; char z3[3]; }; struct S { char z[44]; E e[2]; };
extern "C" { void fn_00046278(E*);
extern "C" void fn_0078a5a4(S* s) { E* e = s->e; for (int i = 0; i < 2; i++, e++) { fn_00046278(e); if (i == 0) { e->a = 3; e->c = 1; e->b = 3; } } } }
