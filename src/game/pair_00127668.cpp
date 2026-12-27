#include "wkc2.h"
#include "wkc2.h"
struct E { char z[32]; u32 k; char q[44]; }; struct S { E e[32]; int n; };
extern "C" E* fn_00127668(S* s, u32 k) { int lo = 0, hi = s->n - 1; E* p = s->e; while (lo <= hi) { int m = (hi - lo + 1) / 2 + lo; E* e = &s->e[m]; if (k == e->k) return e; if (k < e->k) hi = m - 1; else lo = m + 1; } return 0; }
