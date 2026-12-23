extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct Mm { u32 f_0; };
extern __thread Mm tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
struct P { int a, b; };
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
static inline void cp(P* x, const P* y, int n) { for (int i = 0; i < n; i++) x[i] = y[i]; }
struct Hk { P* d; int n; int cap; Hk& operator=(const Hk& o) { if ((cap & 0x3fffffff) < o.n) { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * 8, 24); d = (P*)fn_00c8f588(tls_00bdd1b0_0.f_0, o.n * 8, 24); cap = o.n | (cap & 0x40000000); } n = o.n; cp(d, o.d, n); return *this; } };
struct T { char z[76]; Hk b, a; };
extern "C" void fn_00d117d0(T* t, Hk* x, Hk* y) { *x = t->a; *y = t->b; }
// as .fn_00d117d0 00d117d0
