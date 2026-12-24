extern "C" void stub_any();
#include "wkc2.h"
struct A; struct O { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void a6(A*); virtual void w0(); virtual void w1(); virtual void w2(); virtual void w3(); virtual void w4(); virtual void w5(); virtual void w6(); virtual void a14(A*); virtual void a15(A*); }; struct V { int x; u32 n; O** d; }; struct T : O { int x[2]; V v; V w; };
void f(T* t, A* a) { { V* v = &t->v; for (O** i = v->d, **e = v->d + v->n; i != e; ++i) (*i)->a6(a); } t->a14(a); { V* v = &t->w; for (O** i = v->d, **e = v->d + v->n; i != e; ++i) (*i)->a15(a); } }
// as ._Z1fP1TP1A 00ae9e18
