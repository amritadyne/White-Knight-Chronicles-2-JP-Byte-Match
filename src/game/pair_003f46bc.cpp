#include "wkc2.h"
struct E { int k; char q[68]; }; struct L { char p[2216]; E e[101]; u16 n; }; struct S { char p[8]; L* l; }; 
extern "C" E* fn_003f46bc(S* s, u32 h) { if (!h) return 0; if (!s->l || !s->l->n) return 0; L* l = s->l; int n = l->n; int lo = 0, hi = n - 1; while (lo <= hi) { int m = (hi - lo + 1) / 2 + lo; E* e = &l->e[m]; if (h == e->k) return e; if ((u32)e->k > (u32)h) hi = m - 1; else lo = m + 1; } return 0; }
