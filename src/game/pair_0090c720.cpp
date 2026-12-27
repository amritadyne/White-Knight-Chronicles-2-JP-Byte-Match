#include "wkc2.h"
extern "C" { void fn_00bc8090(void*); struct Btn { char p[56]; u16 a, b, c, d; char q[8]; bool on; }; struct A { char p[40]; u16 n; char q[1562]; Btn m; char r[30]; u16 k; };
extern "C" void fn_0090c720(A* s) { Btn* m = &s->m; fn_00bc8090(m); m->on = 1; u16 n = s->k; if (n > 5) n = 5; m->b = n; m->d = s->n; } }
