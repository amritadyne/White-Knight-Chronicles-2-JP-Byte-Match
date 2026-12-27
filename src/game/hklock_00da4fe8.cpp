extern "C" void stub_any();
#include "wkc2.h"
template <class T_00da4fe8> struct Ar_00da4fe8 { T_00da4fe8* d; int n; int cap; T_00da4fe8& operator[](int i) { return d[i]; } };
struct X_00da4fe8;
struct V_00da4fe8 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void go(X_00da4fe8*); };
struct E_00da4fe8 { int a, b; V_00da4fe8* v; };
struct T_00da4fe8 { int z[3]; Ar_00da4fe8<E_00da4fe8> a; };
extern "C" void fn_00da4fe8(T_00da4fe8* t, X_00da4fe8* x) { Ar_00da4fe8<E_00da4fe8>& a = t->a; E_00da4fe8* p = a.d; E_00da4fe8* e = p + a.n; while (p != e) { V_00da4fe8* v = p->v; p++; if (v) v->go(x); } }
// as .fn_00da4fe8 00da4fe8
