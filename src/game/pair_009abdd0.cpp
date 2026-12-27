#include "wkc2.h"
struct E { char p[4]; int k; char q[28]; }; struct S { char p[28]; E* e; char q[12]; s16 n; };
extern "C" E* fn_009abdd0(S* s, int x) { E* e = s->e; for (s16 i = 0; i < s->n; i++, e++) if (e->k == x) return e; return 0; }
