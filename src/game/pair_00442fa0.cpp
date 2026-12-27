#include "wkc2.h"
struct E { char p[4]; u32 k; char q[4]; }; struct S { char p[24]; int n; E* e; };
extern "C" E* fn_00442fa0(S* s, u32 k) { E* e = s->e; int n = s->n; int lo = 0, hi = n - 1; while (lo <= hi) { int c = (hi - lo + 1) >> 1; int m = c + lo; E* p = &e[m]; if (p->k == k) return p; if (k < p->k) hi = m - 1; else lo = m + 1; } return 0; }
