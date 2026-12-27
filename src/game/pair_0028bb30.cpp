#include "wkc2.h"
#include "wkc2.h"
struct S { char p0[17344]; u32 k, n, m; int a[40]; };
extern "C" int fn_0028bb30(S** q, int id) { S* s = *q; for (u32 i = 0; i < s->m; i++) if (s->a[i] == id) return 1; if (s->k < 3) { s->k++; return 1; } if (s->n < 40) { u32 n = s->n; for (u32 i = 0; i < n; i++) if (s->a[i] == id) return 0; s->n = n + 1; s->a[n] = id; } return 0; }
