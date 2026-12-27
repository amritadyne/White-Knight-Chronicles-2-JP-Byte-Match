#include "wkc2.h"
struct E { char p[4]; int k; char q[32]; }; struct S { char p[4]; E* e; char q[12]; u32 n; };
extern "C" E* fn_0046d4a0(S* s, int x) { E* e = s->e; for (u32 i = 0; i < s->n; i++, e++) if (e->k == x) return e; return 0; }
