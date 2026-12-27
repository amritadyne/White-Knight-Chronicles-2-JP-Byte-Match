#include "wkc2.h"
extern "C" struct O { u32 o, x; }; struct B { int a, b; O e[4]; }; struct S { char* a; int z; B* b; }; extern "C" char* fn_005afc28(S* s, int i, int j) { char* a = s->a; return a + ((O*)(a + s->b->e[i].o))[j].o; }
