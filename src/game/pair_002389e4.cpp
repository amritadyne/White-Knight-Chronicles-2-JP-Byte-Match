#include "wkc2.h"
struct E { int a, b, k; }; struct S { char p[29440]; E e[160]; char q[31]; u8 n; };
extern "C" E* fn_002389e4(S* s, int x) { E* e = s->e; for (u32 i = 0; i != s->n; i++, e++) if (e->k == x) return e; return 0; }
