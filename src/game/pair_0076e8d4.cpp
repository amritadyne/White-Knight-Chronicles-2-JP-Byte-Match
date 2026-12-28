#include "wkc2.h"
struct E { char m[56]; short a, b, c, d; char q[8]; bool f; char z[3]; }; struct S { char p[40]; E e[3]; }; extern "C" void fn_00046278(void*);
extern "C" {
extern "C" void fn_0076e8d4(S* s) {   E* e = s->e; for (u32 i = 0; i != 3; i++) { fn_00046278(e); e->f = 1; if (i == 2) { e->a = 5; e->c = 5; e->b = 4; e->d = 4; } else { e->a = 2; e->c = 2; } e++; }   }
}
