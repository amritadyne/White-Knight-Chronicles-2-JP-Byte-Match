extern "C" void stub_any();
#include "wkc2.h"
template <class T_00de5d60> struct Ar_00de5d60 { T_00de5d60* d; int n; int cap; T_00de5d60& operator[](int i) { return d[i]; } };
typedef __vector float vf;
struct V_00de5d60 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual int n(); virtual vf* f(vf*); };
struct T_00de5d60 { int z[17]; Ar_00de5d60<V_00de5d60*> a; };
extern "C" vf* fn_00de5d60(T_00de5d60* t, vf* o) { Ar_00de5d60<V_00de5d60*>& a = t->a; vf* p = o; for (int i = 0; i < a.n; i++) { V_00de5d60* v = a[i]; v->f(p); p += v->n(); } return o; }
// as .fn_00de5d60 00de5d60
