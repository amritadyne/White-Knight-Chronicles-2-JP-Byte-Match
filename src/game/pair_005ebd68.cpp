#include "wkc2.h"
struct P2 { int v; u8 x, b; }; struct E { P2 a, b, c; }; struct S { char p[4540]; E e[4]; };
extern "C" void fn_005ebd68(S* s, int i, int x, int y, int z) { s->e[i].a.v = y; s->e[i].b.v = x; s->e[i].c.v = z; s->e[i].a.b = 0; s->e[i].b.b = 0; s->e[i].c.b = 0; }
