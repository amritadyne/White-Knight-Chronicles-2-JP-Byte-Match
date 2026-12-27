#include "wkc2.h"
extern "C" void fn_00046278(void*); struct Btn { char p[56]; u16 a, b, c, d; char q[8]; bool on; }; struct A { char p[44]; Btn m; };
extern "C" void fn_0073dab0(A* s) { Btn* m = &s->m; fn_00046278(m); 
m->on = 1;
m->b = 10;
m->d = 10;
m->a = 2;
m->c = 2;
}
