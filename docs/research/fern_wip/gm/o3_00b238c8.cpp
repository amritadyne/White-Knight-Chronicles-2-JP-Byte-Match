#include "wkc2.h"
struct Ix { int z[3]; int id; int y[9]; u32 s; };
struct Mx { int z[5]; int n; Ix** a; };
struct Tx { int z[7]; int n; Mx** m; int y; int m_40[8]; };
static inline void cnt(Tx* t, int* c, u32 lim, int id) { u32 n = t->n; for (u32 i = 0; i < n; i++) { Mx* m = t->m[i]; u32 k = m->n; for (u32 j = 0; j < k; j++) { Ix* x = m->a[j]; if (x->id == id) { u32 s = x->s; if (s < lim) c[s]++; } } } }
void f(volatile Tx* t_c) { Tx* t = (Tx*)t_c; cnt(t, t->m_40, 3, 10); }
// as ._Z1fPV2Tx 00b238c8
