extern "C" void stub_any();
#include "wkc2.h"
template <class T_00f3fdd0> struct Ar_00f3fdd0 { T_00f3fdd0* d; int n; int cap; T_00f3fdd0& operator[](int i) { return d[i]; } };
struct V_00f3fdd0 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void go(); int y[2]; u8 f; u8 g[7]; float t; u8& fl() { return f; } };
struct T_00f3fdd0 { int z[11]; Ar_00f3fdd0<V_00f3fdd0*> a; };
extern "C" void fn_00c922e8(V_00f3fdd0*);
extern "C" void fn_00f3fdd0(T_00f3fdd0* t) { Ar_00f3fdd0<V_00f3fdd0*>& a = t->a; int n = a.n; for (int i = 0; i < n; i++) { V_00f3fdd0* v = a[i]; if (!(v->f & 1)) { v->go(); u8& f = v->fl(); f = f | 1; } fn_00c922e8(v); } a.n = 0; }
// as .fn_00f3fdd0 00f3fdd0
