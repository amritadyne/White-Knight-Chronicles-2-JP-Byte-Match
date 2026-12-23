extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct I { int z[3]; int id; int y[9]; u32 s; };
struct M { int z[5]; int n; I** a; };
struct T { int z[7]; int n; M** m; };
extern "C" void fn_00b23260(T* t, int* c, u32 lim, int id) { u32 n = t->n; for (u32 i = 0; i < n; i++) { M* m = t->m[i]; u32 k = m->n; for (u32 j = 0; j < k; j++) { I* x = m->a[j]; if (x->id == id) { u32 s = x->s; if (s < lim) c[s]++; } } } }
// as .fn_00b23260 00b23260
