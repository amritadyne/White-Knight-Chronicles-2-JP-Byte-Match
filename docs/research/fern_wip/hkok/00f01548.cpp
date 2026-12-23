extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct E;
struct O { int z[18]; Ar<E*> a; };
struct X { int z[10]; Ar<O*> a, b; };
struct Q;
extern "C" { void fn_00cb84b0(void*); int fn_00df2bac(E*); Q* fn_00df3190(E*, int); }
struct T { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void go(Q*); int z[11]; int y; };
extern "C" void fn_00f01548(T* t, X* x) { fn_00cb84b0(&t->y); Ar<O*>* p = &x->a; for (int k = 0; k < 2; k++, p = &x->b) { Ar<O*>& a = *p; for (int i = 0; i < a.n; i++) { O* o = a[i]; for (int j = 0; j < o->a.n; j++) { E* e = o->a[j]; int n = fn_00df2bac(e); for (int m = 0; m < n; m++) t->go(fn_00df3190(e, m)); } } } }
// as .fn_00f01548 00f01548
