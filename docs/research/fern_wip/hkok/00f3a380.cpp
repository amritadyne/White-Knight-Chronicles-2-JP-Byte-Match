extern "C" void stub_any();
#include "wkc2.h"
struct tlsr { void* f_0; };
extern __thread tlsr tls_00bdd1b0_0;
extern "C" { void fn_00c8f930(void*, void*, int, int); void fn_00c922e8(void*); }
template <class T> struct Ar { T* d; int n; int cap; ~Ar() { int k = n; for (int i = 0; i < k; i++) d[i].~T(); if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T), 24); } };
struct E { void* p; int z[19]; ~E() { fn_00c922e8(p); } };
struct B { virtual ~B() {} int z; };
struct M : B { virtual ~M() {} };
struct T : M { Ar<E> a; virtual ~T(); };
T::~T() {}
// as ._ZN1TD1Ev 00f3a380
