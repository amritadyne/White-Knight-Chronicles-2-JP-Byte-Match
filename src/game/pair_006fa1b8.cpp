#include "wkc2.h"
#include "wkc2.h"
struct E { s16 z; s16 k; char z0[54]; s16 a; s16 x; s16 b; char z2[8]; u8 c; char z3[3]; }; struct S { char z[48]; E e[3]; }; extern "C" void fn_00046278(E*);
extern "C" void fn_006fa1b8(S* s) { E* e = s->e; for (int i = 0; i < 2; i++, e++) { fn_00046278(e); e->c = 1; if (i == 0) { e->a = 10; e->b = 10; } else { e->a = 11; e->b = 11; } e->k = 2; } }
