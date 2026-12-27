#include "wkc2.h"
struct E { int a, b, c, d; }; struct S { E z; E e[6]; };
extern "C" void fn_00140ec0(S* s, int a, int b) { E* e = s->e; E* n = s->e + 6; for (; e < n; e++) if (e->b == b && e->a == a) { e->a = 0; e->b = 0; e->c = 0; e->d = 0; return; } }
