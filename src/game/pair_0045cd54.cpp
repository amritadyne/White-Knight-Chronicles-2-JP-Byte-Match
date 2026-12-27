#include "wkc2.h"
extern "C" struct E { u8 a, b, c; u32 t; }; struct S { int z; E* p; int y; int n; }; extern "C" int fn_0045cd54(S* s, u32 x) { E* e = s->p + s->n - 1; while (e->t > x || !e->c) e--; return e->a; }
