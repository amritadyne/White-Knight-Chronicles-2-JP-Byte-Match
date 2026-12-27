extern "C" void stub_any();
#include "wkc2.h"
template <class T_00ddb3d0> struct Ar_00ddb3d0 { T_00ddb3d0* d; int n; int cap; T_00ddb3d0& operator[](int i) { return d[i]; } };
struct I_00ddb3d0 { int z[2]; int* v; int y[2]; int* x; int n; int w[2]; int off; };
struct T_00ddb3d0 { int z[6]; I_00ddb3d0* i; };
struct R_00ddb3d0 { int sum; int m; float av; int mx; };
extern "C" void fn_00ddb3d0(T_00ddb3d0* t, R_00ddb3d0* r) { r->sum += t->i->off; r->m += t->i->off; for (int i = 0; i < t->i->n; i++) { int x = t->i->v[t->i->x[i]]; r->sum += x; r->mx = x < r->mx ? r->mx : x; } r->m += t->i->n; r->av = (float)r->sum / (float)r->m; }
// as .fn_00ddb3d0 00ddb3d0
