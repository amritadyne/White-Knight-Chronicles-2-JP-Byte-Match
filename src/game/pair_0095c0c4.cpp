#include "wkc2.h"
extern "C" struct E { int a, b; u32 f; }; struct S { char p[8]; E* e; char q[16]; u32 n; }; extern "C" void fn_0095c0c4(S* s) { E* e = s->e; for (int n = s->n; n; n--, e++) { if (e->a) e->f |= 0x80000000; } }
