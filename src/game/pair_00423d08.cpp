#include "wkc2.h"
#include "wkc2.h"
struct E { u32 k; }; struct T { int z; u16 n; E** l; }; struct S { T* t; };
extern "C" int fn_00423d08(S* s, u32 k) { T* t = s->t; if (!t->n || !t->l) return 0; int hi = t->n - 1, lo = 0; while (lo <= hi) { int m = ((hi - lo + 1) >> 1) + lo; E* e = t->l[m]; if (e->k == k) return 1; if (k < e->k) hi = m - 1; else lo = m + 1; } return 0; }
