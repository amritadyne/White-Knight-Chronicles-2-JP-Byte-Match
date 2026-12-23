extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct V { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void go(float); int y[2]; u8 f; u8 g[7]; float t; float add(float d) { return d + t; } void up(float d) { t = d + t; } };
struct T { int z[11]; Ar<V*> a; };
extern "C" void fn_00f3fc20(T* t, float d) { Ar<V*>& a = t->a; int n = a.n; for (int i = 0; i < n; i++) { V* v = a[i]; if (v->f & 1) continue; float q = d; q += v->t; v->t = q; v->go(d); } }
// as .fn_00f3fc20 00f3fc20
