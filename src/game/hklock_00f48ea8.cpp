extern "C" void stub_any();
#include "wkc2.h"
template <class T_00f48ea8> struct Ar_00f48ea8 { T_00f48ea8* d; int n; int cap; T_00f48ea8& operator[](int i) { return d[i]; } };
extern "C" void fn_010571c4(void*, int, int);
template <class T_00f48ea8> struct Hk_00f48ea8 { T_00f48ea8* d; int n; int cap; T_00f48ea8& operator[](int i) { return d[i]; } void ss(int m) { int c = cap & 0x3fffffff; if (c < m) { int c2 = c * 2; fn_010571c4(this, m < c2 ? c2 : m, sizeof(T_00f48ea8)); } n = m; } };
struct St_00f48ea8 { Hk_00f48ea8<int> a; Hk_00f48ea8<char> b; float f; };
struct T_00f48ea8;
struct V_00f48ea8 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void go(float, T_00f48ea8*, void*, St_00f48ea8*);  };
struct T_00f48ea8 { char z[48]; V_00f48ea8* v; char y[108]; Hk_00f48ea8<char> a; float f; };
extern "C" void fn_00f48ea8(T_00f48ea8* t, float g, void* x, St_00f48ea8* s) { Hk_00f48ea8<char>& a = t->a; Hk_00f48ea8<char>& b = s->b; b.ss(a.n); s->a.ss(a.n); for (int i = 0; i < a.n; i++) b[i] = a[i]; s->f = t->f; t->v->go(g, t, x, s); for (int i = 0; i < b.n; i++) a[i] = b[i]; t->f = s->f; }
// as .fn_00f48ea8 00f48ea8
