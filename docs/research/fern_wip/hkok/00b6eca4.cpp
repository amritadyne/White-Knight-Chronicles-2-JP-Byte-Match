extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); }
struct stub_C { stub_C(); virtual ~stub_C(); };
struct Rx { int z[4]; int a, b; };
struct Op { Rx* p; Op(Rx* q) : p(q) { if (p) fn_00b2df78(p); } Op(const Op& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op() { if (p) { fn_00b2decc(p); p = 0; } } };
struct Of { void* p; int n; Of(const Of& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T> struct Ar { u32 cap; u32 n; T** d; Ar() : cap(0), n(0), d(0) {} ~Ar() { if (d) { for (u32 i = 0; i < n; i++) { T*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } };
template <int K> struct Kt { char c[K]; };
template <class T> struct Pn { T* p; u32 n; void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; if (m) p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } void al(u32 m) { p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } Pn() : p(0), n(0) {} Pn(u32 m) : p(0), n(0) { if (m) { p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } } ~Pn() { if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; } T& operator[](int i) { return p[i]; } };
struct Nd { char z[8]; char nm[4]; };
struct Tb { int z[7]; int n; Nd** v; };
struct Sr { int z[2]; Tb* t; };
struct Y;
extern "C" int fn_00b0b3f0(Y*, char*);
struct T : stub_C { int z; Pn<int> a; T(Sr* s, Y* y); virtual ~T(); };
T::T(Sr* s, Y* y) { int n = s->t->n; a.rs(n); for (int i = 0; i != n; i++) { int k = fn_00b0b3f0(y, s->t->v[i]->nm); if (k == -1) a[i] = n; else a[i] = k; } }
// as ._ZN1TC1EP2SrP1Y 00b6eca4
