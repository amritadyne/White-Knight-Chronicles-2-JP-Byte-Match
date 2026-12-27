extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); }
struct stub_C_00b6eca4 { stub_C_00b6eca4(); virtual ~stub_C_00b6eca4(); };
struct Rx_00b6eca4 { int z[4]; int a, b; };
struct Op_00b6eca4 { Rx_00b6eca4* p; Op_00b6eca4(Rx_00b6eca4* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b6eca4(const Op_00b6eca4& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b6eca4() { if (p) { fn_00b2decc(p); p = 0; } } };
struct Of_00b6eca4 { void* p; int n; Of_00b6eca4(const Of_00b6eca4& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b6eca4() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b6eca4> struct Ar_00b6eca4 { u32 cap; u32 n; T_00b6eca4** d; Ar_00b6eca4() : cap(0), n(0), d(0) {} ~Ar_00b6eca4() { if (d) { for (u32 i = 0; i < n; i++) { T_00b6eca4*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } };
template <int K> struct Kt_00b6eca4 { char c[K]; };
template <class T_00b6eca4> struct Pn_00b6eca4 { T_00b6eca4* p; u32 n; void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00b6eca4)); p = 0; if (m) p = (T_00b6eca4*)fn_00b2e4dc(m * sizeof(T_00b6eca4), 16); n = m; } void al(u32 m) { p = (T_00b6eca4*)fn_00b2e4dc(m * sizeof(T_00b6eca4), 16); n = m; } Pn_00b6eca4() : p(0), n(0) {} Pn_00b6eca4(u32 m) : p(0), n(0) { if (m) { p = (T_00b6eca4*)fn_00b2e4dc(m * sizeof(T_00b6eca4), 16); n = m; } } ~Pn_00b6eca4() { if (p) fn_00b2e380(p, n * sizeof(T_00b6eca4)); p = 0; n = 0; } T_00b6eca4& operator[](int i) { return p[i]; } };
struct Nd_00b6eca4 { char z[8]; char nm[4]; };
struct Tb_00b6eca4 { int z[7]; int n; Nd_00b6eca4** v; };
struct Sr_00b6eca4 { int z[2]; Tb_00b6eca4* t; };
struct Y_00b6eca4;
extern "C" int fn_00b0b3f0(Y_00b6eca4*, char*);
struct T_00b6eca4 : stub_C_00b6eca4 { int z; Pn_00b6eca4<int> a; T_00b6eca4(Sr_00b6eca4* s, Y_00b6eca4* y); virtual ~T_00b6eca4(); };
T_00b6eca4::T_00b6eca4(Sr_00b6eca4* s, Y_00b6eca4* y) { int n = s->t->n; a.rs(n); for (int i = 0; i != n; i++) { int k = fn_00b0b3f0(y, s->t->v[i]->nm); if (k == -1) a[i] = n; else a[i] = k; } }
// as ._ZN10T_00b6eca4C1EP11Sr_00b6eca4P10Y_00b6eca4 00b6eca4
