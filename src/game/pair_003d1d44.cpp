#include "wkc2.h"
struct Q { int a; volatile u16 n; }; struct S { int a, b; Q* q; };
extern "C" int fn_003d1d44(S* s) { Q* q = s->q; if (!q) return 0; u16 n = q->n; n++; q->n = n; if ((u16)n == 0) q->n = 1; return q->n; }
