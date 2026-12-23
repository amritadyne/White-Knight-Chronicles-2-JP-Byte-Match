extern "C" void stub_any();
#include "wkc2.h"
struct Mm_00f29e60 { u32 f_0; };
extern __thread Mm_00f29e60 tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
extern "C" { void fn_00c922e8(void*); void fn_00c90708(u32, void*); }
template <class T_00f29e60> struct Hk_00f29e60 { T_00f29e60* d; int n; int cap; T_00f29e60& operator[](int i) { return d[i]; } ~Hk_00f29e60() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T_00f29e60), 24); } };
struct E_00f29e60 { int a, b; void* p; void rm() { if (p) fn_00c922e8(p); } };
struct RC_00f29e60 { void* p; ~RC_00f29e60() { if (p) fn_00c922e8(p); } };
struct F8_00f29e60 { int a, b; };
struct B0_00f29e60 { virtual ~B0_00f29e60() {} };
struct B_00f29e60 : B0_00f29e60 { int z; };
struct T_00f29e60 : B_00f29e60 { Hk_00f29e60<E_00f29e60> a; Hk_00f29e60<F8_00f29e60> c; Hk_00f29e60<void*> b; virtual ~T_00f29e60(); };
T_00f29e60::~T_00f29e60() { T_00f29e60* t = this; Hk_00f29e60<E_00f29e60>& x = a; for (int i = 0; i < x.n; i++) if (x[i].p) fn_00c922e8(x[i].p); Hk_00f29e60<void*>& y = t->b; for (int i = 0; i < y.n; i++) fn_00c922e8(y[i]); }
// as ._ZN10T_00f29e60D1Ev 00f29e60
