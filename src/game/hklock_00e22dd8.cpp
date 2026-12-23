extern "C" void stub_any();
#include "wkc2.h"
template <class T_00e22dd8> struct Ar_00e22dd8 { T_00e22dd8* d; int n; int cap; T_00e22dd8& operator[](int i) { return d[i]; } };
struct V_00e22dd8 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void go(int*); };
struct X_00e22dd8 { int z[14]; Ar_00e22dd8<V_00e22dd8*> a; };
struct P_00e22dd8 { int z[10]; Ar_00e22dd8<X_00e22dd8*> a; int y[99]; int q; };
struct T_00e22dd8 { int z[3]; P_00e22dd8* p; };
extern "C" void fn_00e22dd8(T_00e22dd8* t) { Ar_00e22dd8<X_00e22dd8*>& a = t->p->a; for (int i = 0; i < a.n; i++) { Ar_00e22dd8<V_00e22dd8*>& b = a[i]->a; for (int j = 0; j < b.n; j++) b[j]->go(&t->p->q); } }
// as .fn_00e22dd8 00e22dd8
