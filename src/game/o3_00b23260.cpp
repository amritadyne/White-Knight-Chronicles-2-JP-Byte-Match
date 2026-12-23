extern "C" void stub_any();
#include "wkc2.h"
template <class T_00b23260> struct Ar_00b23260 { T_00b23260* d; int n; int cap; T_00b23260& operator[](int i) { return d[i]; } };
struct I_00b23260 { int z[3]; int id; int y[9]; u32 s; };
struct M_00b23260 { int z[5]; int n; I_00b23260** a; };
struct T_00b23260 { int z[7]; int n; M_00b23260** m; };
extern "C" void fn_00b23260(T_00b23260* t, int* c, u32 lim, int id) { u32 n = t->n; for (u32 i = 0; i < n; i++) { M_00b23260* m = t->m[i]; u32 k = m->n; for (u32 j = 0; j < k; j++) { I_00b23260* x = m->a[j]; if (x->id == id) { u32 s = x->s; if (s < lim) c[s]++; } } } }
// as .fn_00b23260 00b23260
