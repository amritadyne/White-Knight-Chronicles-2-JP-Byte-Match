#include "wkc2.h"
extern "C" void fn_00046278(void*); struct Btn { char p[56]; u16 a, b, c, d; char q[8]; bool on; }; struct A { char p[1464]; Btn m; };
extern "C" void fn_00702cac(A* s) { Btn* m = &s->m; fn_00046278(m); 
m->on = 0;
m->a = 0;
m->b = 1;
m->c = 0;
m->d = 1;
}
