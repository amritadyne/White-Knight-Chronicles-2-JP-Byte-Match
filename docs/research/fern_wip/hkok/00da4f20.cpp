extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct X;
struct V { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void go(float, float, X*); };
struct E { int a, b; V* v; };
struct T { int z[3]; Ar<E> a; };
extern "C" void fn_00da4f20(T* t, float a, float b, X* x) { Ar<E>& s = t->a; for (E* p = s.d, *e = s.d + s.n; p != e; p++) if (p->v) p->v->go(a, b, x); }
// as .fn_00da4f20 00da4f20
