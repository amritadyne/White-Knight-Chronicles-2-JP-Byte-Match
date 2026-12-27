#include "wkc2.h"
struct E { int a, b, k; char p[36]; }; struct Q { int n; int z[3]; E e[4]; }; struct S { int z; Q* q; };
extern "C" E* fn_003d1528(S* s, int x) { Q* q = s->q; if (!q) return 0; if (!q->n) return 0; for (E* e = q->e, *z = e + q->n; e < z; e++) if (e->k && e->k == x) return e; return 0; }
