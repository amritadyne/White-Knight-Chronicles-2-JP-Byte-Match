#include "wkc2.h"
struct E { s16 h0, h2; char p[52]; s16 m[4]; char q[8]; u8 on; char r[3]; }; extern "C" void fn_00046278(E*); struct S { char p[48]; E e[3]; }; extern "C" void fn_0076afdc(S* s) { E* e = s->e; for (int i = 0; i < 3; i++, e++) { fn_00046278(e); e->on = 1; if (i == 2) { e->m[0] = 5; e->m[1] = 4; e->m[2] = 5; e->m[3] = 4; } } }
