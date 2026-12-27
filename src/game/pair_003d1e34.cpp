#include "wkc2.h"
struct Q { int a, b; volatile u32 n; }; struct S { int a, b; Q* q; };
extern "C" u32 fn_003d1e34(S* s) { Q* q = s->q; if (!q) return 0; u32 n = q->n + 1; q->n = n; if (n == 0) q->n = 1; return q->n; }
