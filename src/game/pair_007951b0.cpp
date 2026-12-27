#include "wkc2.h"
struct E; extern "C" void fn_00046278(E*); struct E { char z[56]; u16 q[8]; bool b; char z1[3]; void set() { fn_00046278(this); b = true; q[1] = 6; q[3] = 6; } void set2() { q[1] = 6; q[3] = 6; } }; struct S { char z[264676]; E e[2]; }; 
extern "C" void fn_007951b0(S* s) { E* e = s->e; for (int i = 0; i < 2; i++, e++) { fn_00046278(e); e->b = true; e->q[1] = 6; e->q[3] = 6; } }
