#include "wkc2.h"
struct E { char p[56]; short a, b, c, d; char q[8]; u8 on; char r[3]; }; struct S { char p[44]; E e[2]; }; extern "C" void fn_00bc8090(E*);
extern "C" {
extern "C" void fn_0083705c(S* s) { E* e = s->e; for (int i = 0; i < 2; i++, e++) { fn_00bc8090(e); e->on = 1; if (i == 0) { e->a = 2; e->c = 2; e->b = 2; e->d = 2; } else { e->b = 2; e->d = 2; } } }
}
