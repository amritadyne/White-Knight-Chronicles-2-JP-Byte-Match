extern "C" void stub_any();
#include "wkc2.h"
template <class T_00f01548> struct Ar_00f01548 { T_00f01548* d; int n; int cap; T_00f01548& operator[](int i) { return d[i]; } };
struct E_00f01548;
struct O_00f01548 { int z[18]; Ar_00f01548<E_00f01548*> a; };
struct X_00f01548 { int z[10]; Ar_00f01548<O_00f01548*> a, b; };
struct Q_00f01548;
extern "C" { void fn_00cb84b0(void*); int fn_00df2bac(E_00f01548*); Q_00f01548* fn_00df3190(E_00f01548*, int); }
struct T_00f01548 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void go(Q_00f01548*); int z[11]; int y; };
extern "C" void fn_00f01548(T_00f01548* t, X_00f01548* x) { fn_00cb84b0(&t->y); Ar_00f01548<O_00f01548*>* p = &x->a; for (int k = 0; k < 2; k++, p = &x->b) { Ar_00f01548<O_00f01548*>& a = *p; for (int i = 0; i < a.n; i++) { O_00f01548* o = a[i]; for (int j = 0; j < o->a.n; j++) { E_00f01548* e = o->a[j]; int n = fn_00df2bac(e); for (int m = 0; m < n; m++) t->go(fn_00df3190(e, m)); } } } }
// as .fn_00f01548 00f01548
