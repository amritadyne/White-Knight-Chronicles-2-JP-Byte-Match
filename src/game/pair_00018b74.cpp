#include "wkc2.h"
struct E { int k; char q[236]; }; struct S { char p[20164]; E* e; int n; };
extern "C" E* fn_00018b74(S* s, u32 k) { if (!s->e) return 0; if (s->n <= 0) return 0; E* p = s->e; int n = s->n; int lo = 0, hi = n - 1; while (lo <= hi) { int m = (hi - lo + 1) / 2 + lo; E* e = &p[m]; if (k == e->k) return e; if ((u32)k < (u32)e->k) hi = m - 1; else lo = m + 1; } return 0; }
