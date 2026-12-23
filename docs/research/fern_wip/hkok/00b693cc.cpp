extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct O { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual u32 go(O**, u32); };
struct AA { int cap; int n; O** a; O** b() { return a; } O** e() { return a + n; } };
struct T { int z[56]; AA l; };
extern "C" u32 fn_00b693cc(T* t, O** o, u32 n) { u32 c = 0; if (n) { AA* l = &t->l; *o = (O*)t; c = 1; o++; n--; O** e = l->e(); for (O** p = l->b(); p != e; p++) { u32 k = (*p)->go(o, n); n -= k; o += k; c += k; } } return c; }
// as .fn_00b693cc 00b693cc
