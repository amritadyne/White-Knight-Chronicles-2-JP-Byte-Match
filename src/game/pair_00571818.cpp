#include "wkc2.h"
extern "C" struct Fx { int a, b; u32 c; int d; }; struct E { Fx f[12]; char p[12]; }; struct K { char p[3168]; E e[4]; }; struct S { K* k; }; extern "C" void fn_00571818(S* s, int i, int j, int v) { s->k->e[i].f[j].c = v; }
