#include "wkc2.h"
struct E { u32 k; char q[8]; }; struct P { E e[152]; u16 n; }; struct S { int z[3]; P* t; };
extern "C" E* fn_003a07b0(S* s, u32 k) { P* t = s->t; E* e = t->e; int n = t->n; int lo = 0, hi = n - 1; while (lo <= hi) { int c = (hi - lo + 1) >> 1; int m = c + lo; E* p = &e[m]; if (p->k == k) return p; if (k < p->k) hi = m - 1; else lo = m + 1; } return 0; }
