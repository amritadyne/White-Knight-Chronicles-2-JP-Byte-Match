extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct V { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void go(int*); };
struct X { int z[14]; Ar<V*> a; };
struct P { int z[10]; Ar<X*> a; int y[99]; int q; };
struct T { int z[3]; P* p; };
extern "C" void fn_00e22dd8(T* t) { Ar<X*>& a = t->p->a; for (int i = 0; i < a.n; i++) { Ar<V*>& b = a[i]->a; for (int j = 0; j < b.n; j++) b[j]->go(&t->p->q); } }
// as .fn_00e22dd8 00e22dd8
