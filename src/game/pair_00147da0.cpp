#include "wkc2.h"
struct E { int k, a, b; u32 n; }; struct S { char p[20]; E e[2]; };
extern "C" E* fn_00147da0(S* s, int x, u32 n) { for (int i = 0; i < 2; i++) { E* e = &s->e[i]; if (e->k == x && e->n >= n) return e; } return 0; }
