#include "wkc2.h"
struct Ix_00b23834 { int z[3]; int id; int y[9]; u32 s; };
struct Mx_00b23834 { int z[5]; int n; Ix_00b23834** a; };
struct Tx_00b23834 { int z[7]; int n; Mx_00b23834** m; int y; int m_40[8]; };
static inline void cnt(Tx_00b23834* t, int* c, u32 lim, int id) { u32 n = t->n; for (u32 i = 0; i < n; i++) { Mx_00b23834* m = t->m[i]; u32 k = m->n; for (u32 j = 0; j < k; j++) { Ix_00b23834* x = m->a[j]; if (x->id == id) { u32 s = x->s; if (s < lim) c[s]++; } } } }
void f_00b23834(volatile Tx_00b23834* t_c) { Tx_00b23834* t = (Tx_00b23834*)t_c; cnt(t, t->m_40, 5, 8); }
// as ._Z10f_00b23834PV11Tx_00b23834 00b23834
