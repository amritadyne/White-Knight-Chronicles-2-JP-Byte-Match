#include "wkc2.h"
struct E { int a; int b, c; }; struct S { char p[1496]; E e[8]; };
extern "C" void fn_00953364(S* s, int a, int b) { if (!a || !b) return; for (int i = 0; i < 8; i++) { E* e = &s->e[i]; if (!e->b) { e->b = a; e->a = b; return; } } }
