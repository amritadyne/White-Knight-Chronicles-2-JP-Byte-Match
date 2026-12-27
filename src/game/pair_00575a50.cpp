#include "wkc2.h"
extern "C" struct E { int a, b; }; struct K { char p[20212]; E e[80]; }; struct S { K* k; }; extern "C" void* fn_00575a50(S* s, u32 i) { void* r = 0; K* k = s->k; if (i < 80) r = &k->e[i]; return r; }
