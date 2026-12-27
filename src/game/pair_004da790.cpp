#include "wkc2.h"
extern "C" struct S { char q[104]; u16 n; char r[10]; float* p; }; extern "C" void fn_004da790(S* s, float x) { for (int i = 0; i < s->n; i++) s->p[i] = x; }
