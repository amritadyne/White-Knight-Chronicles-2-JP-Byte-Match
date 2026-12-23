extern "C" void stub_any();
#include "wkc2.h"
template <class T_00f3fc20> struct Ar_00f3fc20 { T_00f3fc20* d; int n; int cap; T_00f3fc20& operator[](int i) { return d[i]; } };
struct V_00f3fc20 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void go(float); int y[2]; u8 f; u8 g[7]; float t; float add(float d) { return d + t; } void up(float d) { t = d + t; } };
struct T_00f3fc20 { int z[11]; Ar_00f3fc20<V_00f3fc20*> a; };
extern "C" void fn_00f3fc20(T_00f3fc20* t, float d) { Ar_00f3fc20<V_00f3fc20*>& a = t->a; int n = a.n; for (int i = 0; i < n; i++) { V_00f3fc20* v = a[i]; if (v->f & 1) continue; float q = d; q += v->t; v->t = q; v->go(d); } }
// as .fn_00f3fc20 00f3fc20
