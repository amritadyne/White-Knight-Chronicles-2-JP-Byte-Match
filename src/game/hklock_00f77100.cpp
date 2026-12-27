extern "C" void stub_any();
#include "wkc2.h"
template <class T_00f77100> struct Ar_00f77100 { T_00f77100* d; int n; int cap; T_00f77100& operator[](int i) { return d[i]; } };
struct P_00f77100 { int z[4]; int n; void* s; int y[2]; int m; };
struct T_00f77100 { P_00f77100* p; void* d; int z[5]; int* a; int y[2]; u8 b0, b1; int* c; };
extern "C" void fn_01057484(void*, void*, int);
extern "C" void fn_00f77100(T_00f77100* t) { fn_01057484(t->d, t->p->s, t->p->n * 48); for (int i = 0; i < t->p->n; i++) t->a[i] = 2; t->b0 = 0; t->b1 = 1; for (int i = 0; i < t->p->m; i++) t->c[i] = 0; }
// as .fn_00f77100 00f77100
