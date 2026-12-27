#include "wkc2.h"
extern "C" struct E { char p[12]; u8 b; char q[23]; }; struct S { char p[128]; E e[4]; }; extern "C" void fn_00154c84(S* s, int i) { s->e[i].b = 1; }
