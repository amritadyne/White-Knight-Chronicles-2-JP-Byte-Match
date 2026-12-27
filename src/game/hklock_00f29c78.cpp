extern "C" void stub_any();
#include "wkc2.h"
template <class T_00f29c78> struct Ar_00f29c78 { T_00f29c78* d; int n; int cap; T_00f29c78& operator[](int i) { return d[i]; } };
extern "C" { void fn_00c922e8(void*); void fn_00c91ca4(void*); }
struct E_00f29c78 { char z[64]; void* s[4]; };
struct A_00f29c78 { E_00f29c78* d; int n, c; };
struct O_00f29c78 { char z[24]; A_00f29c78 a; };
struct Rf_00f29c78 { O_00f29c78* o; int j; };
struct G_00f29c78 { int off, n, c; };
struct T_00f29c78 { int z[2]; G_00f29c78* g; int y[2]; Rf_00f29c78* r; };
extern "C" void fn_00f29c78(T_00f29c78* t, int k, int c, void* x) { G_00f29c78& g = t->g[k]; for (int i = 0; i < g.n; i++) { Rf_00f29c78& r = t->r[g.off + i]; A_00f29c78& a = r.o->a; void* q = a.d[r.j].s[c]; if (q) fn_00c922e8(q); a.d[r.j].s[c] = x; if (x) fn_00c91ca4(x); } }
// as .fn_00f29c78 00f29c78
