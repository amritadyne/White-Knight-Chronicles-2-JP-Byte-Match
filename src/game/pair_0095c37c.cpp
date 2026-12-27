#include "wkc2.h"
struct E { char p[96]; int k; char q[12]; }; struct S { char p[24]; E* e; u32 n; };
extern "C" E* fn_0095c37c(S* s, int x) { E* e = s->e; for (u32 i = 0; i < s->n; i++, e++) if (e->k == x) return e; return 0; }
