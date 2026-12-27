extern "C" void stub_any();
#include "wkc2.h"
struct A_00ae9e18; struct O_00ae9e18 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void a6(A_00ae9e18*); virtual void w0(); virtual void w1(); virtual void w2(); virtual void w3(); virtual void w4(); virtual void w5(); virtual void w6(); virtual void a14(A_00ae9e18*); virtual void a15(A_00ae9e18*); }; struct V_00ae9e18 { int x; u32 n; O_00ae9e18** d; }; struct T_00ae9e18 : O_00ae9e18 { int x[2]; V_00ae9e18 v; V_00ae9e18 w; };
void f_00ae9e18(T_00ae9e18* t, A_00ae9e18* a) { { V_00ae9e18* v = &t->v; for (O_00ae9e18** i = v->d, **e = v->d + v->n; i != e; ++i) (*i)->a6(a); } t->a14(a); { V_00ae9e18* v = &t->w; for (O_00ae9e18** i = v->d, **e = v->d + v->n; i != e; ++i) (*i)->a15(a); } }
// as ._Z10f_00ae9e18P10T_00ae9e18P10A_00ae9e18 00ae9e18
