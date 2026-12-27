extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); }
struct stub_C_00b6ee28 { stub_C_00b6ee28(); virtual ~stub_C_00b6ee28(); };
struct Rx_00b6ee28 { int z[4]; int a, b; };
struct Op_00b6ee28 { Rx_00b6ee28* p; Op_00b6ee28(Rx_00b6ee28* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b6ee28(const Op_00b6ee28& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b6ee28() { if (p) { fn_00b2decc(p); p = 0; } } };
struct Of_00b6ee28 { void* p; int n; Of_00b6ee28(const Of_00b6ee28& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b6ee28() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b6ee28> struct Ar_00b6ee28 { u32 cap; u32 n; T_00b6ee28** d; Ar_00b6ee28() : cap(0), n(0), d(0) {} ~Ar_00b6ee28() { if (d) { for (u32 i = 0; i < n; i++) { T_00b6ee28*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } };
template <int K> struct Kt_00b6ee28 { char c[K]; };
template <class T_00b6ee28> struct Pn_00b6ee28 { T_00b6ee28* p; u32 n; void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00b6ee28)); p = 0; if (m) p = (T_00b6ee28*)fn_00b2e4dc(m * sizeof(T_00b6ee28), 16); n = m; } void al(u32 m) { p = (T_00b6ee28*)fn_00b2e4dc(m * sizeof(T_00b6ee28), 16); n = m; } Pn_00b6ee28() : p(0), n(0) {} Pn_00b6ee28(u32 m) : p(0), n(0) { if (m) { p = (T_00b6ee28*)fn_00b2e4dc(m * sizeof(T_00b6ee28), 16); n = m; } } ~Pn_00b6ee28() { if (p) fn_00b2e380(p, n * sizeof(T_00b6ee28)); p = 0; n = 0; } T_00b6ee28& operator[](int i) { return p[i]; } };
struct Nd_00b6ee28 { char z[8]; char nm[4]; };
struct Tb_00b6ee28 { int z[7]; int n; Nd_00b6ee28** v; };
struct Sr_00b6ee28 { int z[2]; Tb_00b6ee28* t; };
struct Y_00b6ee28;
extern "C" int fn_00b0b3f0(Y_00b6ee28*, char*);
struct T_00b6ee28 : stub_C_00b6ee28 { int z; Pn_00b6ee28<int> a; T_00b6ee28(Sr_00b6ee28* s, Y_00b6ee28* y); virtual ~T_00b6ee28(); };
T_00b6ee28::T_00b6ee28(Sr_00b6ee28* s, Y_00b6ee28* y) { u32 n = s->t->n; a.rs(n); for (u32 i = 0; i < n; i++) { int k = fn_00b0b3f0(y, s->t->v[i]->nm); if (k == -1) a[i] = n; else a[i] = k; } }
// as ._ZN10T_00b6ee28C1EP11Sr_00b6ee28P10Y_00b6ee28 00b6ee28
