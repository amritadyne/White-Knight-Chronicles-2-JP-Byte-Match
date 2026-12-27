#include "wkc2.h"
extern "C" { void fn_00046278(void*); struct E { char p[56]; u16 a, b, c, d; char q[8]; bool f; }; struct A { char p[59524]; E e; };
extern "C" void fn_00714cec(A* a) { E* e = &a->e; fn_00046278(e); 
e->b = 4;
e->d = 4;
e->f = 1;
 } }
