extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
extern "C" { void fn_00c922e8(void*); void fn_00c91ca4(void*); }
struct E { char z[64]; void* s[4]; };
struct A { E* d; int n, c; };
struct O { char z[24]; A a; };
struct Rf { O* o; int j; };
struct G { int off, n, c; };
struct T { int z[2]; G* g; int y[2]; Rf* r; };
extern "C" void fn_00f29c78(T* t, int k, int c, void* x) { G& g = t->g[k]; for (int i = 0; i < g.n; i++) { Rf& r = t->r[g.off + i]; A& a = r.o->a; void* q = a.d[r.j].s[c]; if (q) fn_00c922e8(q); a.d[r.j].s[c] = x; if (x) fn_00c91ca4(x); } }
// as .fn_00f29c78 00f29c78
