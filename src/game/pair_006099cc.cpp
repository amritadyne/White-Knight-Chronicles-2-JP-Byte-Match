#include "wkc2.h"
extern "C" { void fn_00046278(void*); struct Btn { char p[56]; u16 a, b, c, d; char q[8]; bool on; }; struct A { char p[1332]; Btn m; };
int fn_006099cc(A* s) { Btn* m = &s->m; fn_00046278(m);
m->on = 1;
m->a = 0;
m->b = 8;
m->c = 0;
m->d = 0;
return 0; } }
