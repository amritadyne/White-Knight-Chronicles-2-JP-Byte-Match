#include "wkc2.h"
struct E { int z, k; char p[40]; }; struct Q { int z; E* e; int n; }; struct S { char p[44]; Q* q; };
extern "C" E* fn_00968fa0(S* s, float t) { Q* q = s->q; if (!q) return 0; for (int i = 0; i < q->n; i++) { E* e = &q->e[i]; if (e && e->k == t) return e; } return 0; }
