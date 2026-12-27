#include "wkc2.h"
struct E { char p[10]; u16 k; char q[300]; E* n; }; struct S { char p[11684]; E* h; };
extern "C" void fn_002bdd38(S* s, u16 k, u16 v) { for (E* e = s->h; e; e = e->n) if (e->k == k) e->k = v; }
