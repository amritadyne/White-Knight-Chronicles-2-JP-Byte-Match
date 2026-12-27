#include "wkc2.h"
struct K { int k; }; struct E { K* p; char q[20]; }; struct Q { int z[2]; E* e; int y; u32 a : 16, n : 4, b : 12; }; struct S { Q* q; };
extern "C" int fn_00425f88(S* s, int x) { Q* q = s->q; for (u32 i = 0; i < q->n; i++) if (q->e[i].p->k == x) return i; return -1; }
