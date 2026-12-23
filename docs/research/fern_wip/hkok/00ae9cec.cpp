extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct X;
struct O { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void a5(X*); virtual void w0(); virtual void w1(); virtual void w2(); virtual void w3(); virtual void w4(); virtual void w5(); virtual void a12(X*); };
struct AA { int cap; int n; O** a; O** b() { return a; } O** e() { return a + n; } };
struct T { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void go(X*); int z[2]; AA l; AA m; };
extern "C" void fn_00ae9cec(T* t, X* x) { { AA* l = &t->l; O** e = l->e(); for (O** p = l->b(); p != e; p++) (*p)->a5(x); } t->go(x); { AA* l = &t->m; O** e = l->e(); for (O** p = l->b(); p != e; p++) (*p)->a12(x); } }
// as .fn_00ae9cec 00ae9cec
