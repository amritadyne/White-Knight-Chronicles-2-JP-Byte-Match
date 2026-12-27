#include "wkc2.h"
struct E { char p[12]; int k; char q[4]; }; struct S { char p[24]; E* e; char q[4]; int n; };
extern "C" E* fn_000331dc(S* s, u32 k) { if (!k) return 0; if (!s->e || !s->n) return 0; E* p = s->e; int n = s->n; int lo = 0, hi = n - 1; while (lo <= hi) { int m = (hi - lo + 1) / 2 + lo; E* e = &p[m]; if (k == e->k) return e; if ((u32)k < (u32)e->k) hi = m - 1; else lo = m + 1; } return 0; }
