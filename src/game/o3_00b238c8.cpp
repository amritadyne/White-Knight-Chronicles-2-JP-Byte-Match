#include "wkc2.h"
struct Ix_00b238c8 { int z[3]; int id; int y[9]; u32 s; };
struct Mx_00b238c8 { int z[5]; int n; Ix_00b238c8** a; };
struct Tx_00b238c8 { int z[7]; int n; Mx_00b238c8** m; int y; int m_40[8]; };
static inline void cnt(Tx_00b238c8* t, int* c, u32 lim, int id) { u32 n = t->n; for (u32 i = 0; i < n; i++) { Mx_00b238c8* m = t->m[i]; u32 k = m->n; for (u32 j = 0; j < k; j++) { Ix_00b238c8* x = m->a[j]; if (x->id == id) { u32 s = x->s; if (s < lim) c[s]++; } } } }
void f_00b238c8(volatile Tx_00b238c8* t_c) { Tx_00b238c8* t = (Tx_00b238c8*)t_c; cnt(t, t->m_40, 3, 10); }
// as ._Z10f_00b238c8PV11Tx_00b238c8 00b238c8
