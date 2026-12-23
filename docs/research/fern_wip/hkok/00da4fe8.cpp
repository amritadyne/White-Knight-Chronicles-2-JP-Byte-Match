extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct X;
struct V { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void go(X*); };
struct E { int a, b; V* v; };
struct T { int z[3]; Ar<E> a; };
extern "C" void fn_00da4fe8(T* t, X* x) { Ar<E>& a = t->a; E* p = a.d; E* e = p + a.n; while (p != e) { V* v = p->v; p++; if (v) v->go(x); } }
// as .fn_00da4fe8 00da4fe8
