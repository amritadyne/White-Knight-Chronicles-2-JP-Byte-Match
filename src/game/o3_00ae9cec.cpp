extern "C" void stub_any();
#include "wkc2.h"
template <class T_00ae9cec> struct Ar_00ae9cec { T_00ae9cec* d; int n; int cap; T_00ae9cec& operator[](int i) { return d[i]; } };
struct X_00ae9cec;
struct O_00ae9cec { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void a5(X_00ae9cec*); virtual void w0(); virtual void w1(); virtual void w2(); virtual void w3(); virtual void w4(); virtual void w5(); virtual void a12(X_00ae9cec*); };
struct AA_00ae9cec { int cap; int n; O_00ae9cec** a; O_00ae9cec** b() { return a; } O_00ae9cec** e() { return a + n; } };
struct T_00ae9cec { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void go(X_00ae9cec*); int z[2]; AA_00ae9cec l; AA_00ae9cec m; };
extern "C" void fn_00ae9cec(T_00ae9cec* t, X_00ae9cec* x) { { AA_00ae9cec* l = &t->l; O_00ae9cec** e = l->e(); for (O_00ae9cec** p = l->b(); p != e; p++) (*p)->a5(x); } t->go(x); { AA_00ae9cec* l = &t->m; O_00ae9cec** e = l->e(); for (O_00ae9cec** p = l->b(); p != e; p++) (*p)->a12(x); } }
// as .fn_00ae9cec 00ae9cec
