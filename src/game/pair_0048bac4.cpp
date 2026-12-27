#include "wkc2.h"
struct E { char p[48]; }; struct S { char p[4]; E* a; char q[12]; E* b; char r[44]; int k; };
extern "C" E* fn_0048bac4(S* s, int i) { E* p = 0; switch (s->k) { case 1: p = s->a; break; case 2: p = s->b; break; } if (p) p += i; return p; }
