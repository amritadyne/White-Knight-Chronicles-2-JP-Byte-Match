#include "wkc2.h"
struct E { char p[56]; int k; char q[16]; }; struct S { char p[16]; E* e; char q[8]; s16 n; };
extern "C" E* fn_00994554(S* s, int x) { E* e = s->e; for (s16 i = 0; i < s->n; i++, e++) if (e->k == x) return e; return 0; }
