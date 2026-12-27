#include "wkc2.h"
struct E; extern "C" void fn_00046278(E*); struct E { char z[56]; u16 q[8]; bool b; char z1[3]; void set() { fn_00046278(this); b = true; q[2] = 2; q[0] = 2; } void set2() { q[2] = 2; q[0] = 2; } }; struct S { S() {} char z[75312]; E e[6]; }; 
extern "C" void fn_006d5708(S* s) { E* e = s->e; for (int i = 0; 6 > i; i++, e++) { fn_00046278(e); e->b = true; e->q[0] = 2; e->q[2] = 2;} }
