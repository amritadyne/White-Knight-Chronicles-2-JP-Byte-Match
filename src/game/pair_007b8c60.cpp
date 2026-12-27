#include "wkc2.h"
extern "C" void fn_00046278(void*); struct Btn { char p[56]; u16 a, b, c, d; char q[8]; bool on; }; struct A { char p[14716]; Btn m; };
extern "C" void fn_007b8c60(A* s) { Btn* m = &s->m; fn_00046278(m); 
m->on = 1;
m->b = 0;
m->d = 0;
m->a = 1;
m->c = 1;
}
