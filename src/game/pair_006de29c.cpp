#include "wkc2.h"
struct E { char z[56]; s16 a, b, c, d; char z2[8]; u8 e; char z3[3]; }; struct S { char z[17764]; E e[2]; };
extern "C" { void fn_00046278(E*);
extern "C" void fn_006de29c(S* s) { E* e = s->e; for (int i = 0; i < 2; i++, e++) { fn_00046278(e); e->e = 1; if (i == 0) { e->a = 0; e->b = 2; e->c = 0; e->d = 2; } } } }
