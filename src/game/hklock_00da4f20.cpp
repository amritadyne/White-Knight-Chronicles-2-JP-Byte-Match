extern "C" void stub_any();
#include "wkc2.h"
template <class T_00da4f20> struct Ar_00da4f20 { T_00da4f20* d; int n; int cap; T_00da4f20& operator[](int i) { return d[i]; } };
struct X_00da4f20;
struct V_00da4f20 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void go(float, float, X_00da4f20*); };
struct E_00da4f20 { int a, b; V_00da4f20* v; };
struct T_00da4f20 { int z[3]; Ar_00da4f20<E_00da4f20> a; };
extern "C" void fn_00da4f20(T_00da4f20* t, float a, float b, X_00da4f20* x) { Ar_00da4f20<E_00da4f20>& s = t->a; for (E_00da4f20* p = s.d, *e = s.d + s.n; p != e; p++) if (p->v) p->v->go(a, b, x); }
// as .fn_00da4f20 00da4f20
