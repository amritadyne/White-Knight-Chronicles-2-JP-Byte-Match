extern "C" void stub_any();
#include "wkc2.h"
struct Mm { u32 f_0; };
extern __thread Mm tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
template <class T> struct Hk { T* d; int n; int cap; T& operator[](int i) { return d[i]; } void clr() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * 4, 24); d = 0; n = 0; cap = (cap & 0x40000000) | 0x80000000; } ~Hk() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T), 24); } };
struct P { int size; int cur; Hk<void*> a; void all() { Hk<void*>& a = this->a; for (int i = 0; i < a.n; i++) fn_00c8f930(tls_00bdd1b0_0.f_0, a[i], size, 1); a.clr(); cur = size; } ~P(); };
P::~P() { all(); }
// as ._ZN1PD1Ev 00ca6ec0
