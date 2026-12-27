#include "wkc2.h"
extern "C" void fn_00046278(void*); struct Btn { char p[56]; u16 a, b, c, d; char q[8]; bool on; }; struct A { char p[324]; Btn m; };
extern "C" void fn_00759ea0(A* s) { Btn* m = &s->m; fn_00046278(m); 
m->on = 1;
m->a = 0;
m->b = 2;
m->c = 0;
m->d = 2;
}
