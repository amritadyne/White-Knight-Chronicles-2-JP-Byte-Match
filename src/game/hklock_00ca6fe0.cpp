extern "C" void stub_any();
#include "wkc2.h"
struct Mm_00ca6fe0 { u32 f_0; };
extern __thread Mm_00ca6fe0 tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
template <class T_00ca6fe0> struct Hk_00ca6fe0 { T_00ca6fe0* d; int n; int cap; T_00ca6fe0& operator[](int i) { return d[i]; } void clr() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * 4, 24); d = 0; n = 0; cap = (cap & 0x40000000) | 0x80000000; } ~Hk_00ca6fe0() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T_00ca6fe0), 24); } };
struct P_00ca6fe0 { int size; int cur; Hk_00ca6fe0<void*> a; void all() { Hk_00ca6fe0<void*>& a = this->a; for (int i = 0; i < a.n; i++) fn_00c8f930(tls_00bdd1b0_0.f_0, a[i], size, 1); a.clr(); cur = size; } ~P_00ca6fe0(); };
P_00ca6fe0::~P_00ca6fe0() { all(); }
// as ._ZN10P_00ca6fe0D1Ev 00ca6fe0
