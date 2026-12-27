extern "C" void stub_any();
#include "wkc2.h"
template <class T_00d117d0> struct Ar_00d117d0 { T_00d117d0* d; int n; int cap; T_00d117d0& operator[](int i) { return d[i]; } };
struct Mm_00d117d0 { u32 f_0; };
extern __thread Mm_00d117d0 tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
struct P_00d117d0 { int a, b; };
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
static inline void cp(P_00d117d0* x, const P_00d117d0* y, int n) { for (int i = 0; i < n; i++) x[i] = y[i]; }
struct Hk_00d117d0 { P_00d117d0* d; int n; int cap; Hk_00d117d0& operator=(const Hk_00d117d0& o) { if ((cap & 0x3fffffff) < o.n) { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * 8, 24); d = (P_00d117d0*)fn_00c8f588(tls_00bdd1b0_0.f_0, o.n * 8, 24); cap = o.n | (cap & 0x40000000); } n = o.n; cp(d, o.d, n); return *this; } };
struct T_00d117d0 { char z[76]; Hk_00d117d0 b, a; };
extern "C" void fn_00d117d0(T_00d117d0* t, Hk_00d117d0* x, Hk_00d117d0* y) { *x = t->a; *y = t->b; }
// as .fn_00d117d0 00d117d0
