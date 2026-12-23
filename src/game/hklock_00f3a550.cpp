extern "C" void stub_any();
#include "wkc2.h"
struct tlsr_00f3a550 { void* f_0; };
extern __thread tlsr_00f3a550 tls_00bdd1b0_0;
extern "C" { void fn_00c8f930(void*, void*, int, int); void fn_00c922e8(void*); }
template <class T_00f3a550> struct Ar_00f3a550 { T_00f3a550* d; int n; int cap; ~Ar_00f3a550() { int k = n; for (int i = 0; i < k; i++) d[i].~T_00f3a550(); if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T_00f3a550), 24); } };
struct E_00f3a550 { void* p; int z[19]; ~E_00f3a550() { fn_00c922e8(p); } };
struct B_00f3a550 { virtual ~B_00f3a550() {} int z; };
struct M_00f3a550 : B_00f3a550 { virtual ~M_00f3a550() {} };
struct T_00f3a550 : M_00f3a550 { Ar_00f3a550<E_00f3a550> a; virtual ~T_00f3a550(); };
T_00f3a550::~T_00f3a550() {}
// as ._ZN10T_00f3a550D1Ev 00f3a550
