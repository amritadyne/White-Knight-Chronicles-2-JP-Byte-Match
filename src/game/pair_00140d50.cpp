#include "wkc2.h"
struct E { int a, b, c, d; }; struct S { E z; E e[6]; };
extern "C" void fn_00140d50(S* s, int a, int b, int c) { E* e = s->e; E* n = s->e + 6; for (; n > e; e++) { if (e->b == 0 && e->a == 0) { e->b = b; e->a = a; e->c = c; e->d = 0; return; } } }
