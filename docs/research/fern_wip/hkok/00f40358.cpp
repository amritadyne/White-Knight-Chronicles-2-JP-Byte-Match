extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct V { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void go(); int y[2]; u8 f; u8 g[7]; float t; u8& fl() { return f; } };
struct T { int z[11]; Ar<V*> a; };
extern "C" void fn_00c922e8(V*);
extern "C" void fn_00f40358(T* t) { Ar<V*>& a = t->a; int n = a.n; for (int i = 0; i < n; i++) { V* v = a[i]; if (!(v->f & 1)) { v->go(); u8& f = v->fl(); f = f | 1; } fn_00c922e8(v); } a.n = 0; }
// as .fn_00f40358 00f40358
