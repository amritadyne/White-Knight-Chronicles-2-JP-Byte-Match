extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
extern "C" void fn_010571c4(void*, int, int);
template <class T> struct Hk { T* d; int n; int cap; T& operator[](int i) { return d[i]; } void ss(int m) { int c = cap & 0x3fffffff; if (c < m) { int c2 = c * 2; fn_010571c4(this, m < c2 ? c2 : m, sizeof(T)); } n = m; } };
struct St { Hk<int> a; Hk<char> b; float f; };
struct T;
struct V { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void go(float, T*, void*, St*);  };
struct T { char z[48]; V* v; char y[108]; Hk<char> a; float f; };
extern "C" void fn_00f48ea8(T* t, float g, void* x, St* s) { Hk<char>& a = t->a; Hk<char>& b = s->b; b.ss(a.n); s->a.ss(a.n); for (int i = 0; i < a.n; i++) b[i] = a[i]; s->f = t->f; t->v->go(g, t, x, s); for (int i = 0; i < b.n; i++) a[i] = b[i]; t->f = s->f; }
// as .fn_00f48ea8 00f48ea8
