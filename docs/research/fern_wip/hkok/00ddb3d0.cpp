extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct I { int z[2]; int* v; int y[2]; int* x; int n; int w[2]; int off; };
struct T { int z[6]; I* i; };
struct R { int sum; int m; float av; int mx; };
extern "C" void fn_00ddb3d0(T* t, R* r) { r->sum += t->i->off; r->m += t->i->off; for (int i = 0; i < t->i->n; i++) { int x = t->i->v[t->i->x[i]]; r->sum += x; r->mx = x < r->mx ? r->mx : x; } r->m += t->i->n; r->av = (float)r->sum / (float)r->m; }
// as .fn_00ddb3d0 00ddb3d0
