extern "C" void stub_any();
#include "wkc2.h"
struct Mm_00f2a1d0 { u32 f_0; };
extern __thread Mm_00f2a1d0 tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
extern "C" { void fn_00c922e8(void*); void fn_00c90708(u32, void*); }
template <class T_00f2a1d0> struct Hk_00f2a1d0 { T_00f2a1d0* d; int n; int cap; T_00f2a1d0& operator[](int i) { return d[i]; } ~Hk_00f2a1d0() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T_00f2a1d0), 24); } };
struct E_00f2a1d0 { int a, b; void* p; void rm() { if (p) fn_00c922e8(p); } };
struct RC_00f2a1d0 { void* p; ~RC_00f2a1d0() { if (p) fn_00c922e8(p); } };
struct F8_00f2a1d0 { int a, b; };
struct B0_00f2a1d0 { virtual ~B0_00f2a1d0() {} };
struct B_00f2a1d0 : B0_00f2a1d0 { int z; };
struct T_00f2a1d0 : B_00f2a1d0 { Hk_00f2a1d0<E_00f2a1d0> a; Hk_00f2a1d0<F8_00f2a1d0> c; Hk_00f2a1d0<void*> b; virtual ~T_00f2a1d0(); };
T_00f2a1d0::~T_00f2a1d0() { T_00f2a1d0* t = this; Hk_00f2a1d0<E_00f2a1d0>& x = a; for (int i = 0; i < x.n; i++) if (x[i].p) fn_00c922e8(x[i].p); Hk_00f2a1d0<void*>& y = t->b; for (int i = 0; i < y.n; i++) fn_00c922e8(y[i]); }
// as ._ZN10T_00f2a1d0D1Ev 00f2a1d0
