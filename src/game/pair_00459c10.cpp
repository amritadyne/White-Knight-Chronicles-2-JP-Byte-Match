#include "wkc2.h"
struct E { u32 k; char q[40]; }; struct S { int z; E* e; int y[5]; int n; E* at(int i) { return &e[i]; } }; static inline int avg(int a, int b) { return (a + b) / 2; }
extern "C" E* fn_00459c10(S* s, u32 k) { if (s->n) { int hi = s->n - 1, lo = 0; while (!(hi < lo)) { int m = (hi + lo) / 2; E* e = s->at(m); if (e->k == k) return e; if (k > e->k) lo = m + 1; else hi = m - 1; } } return 0; }
