extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); }
struct stub_C_00b6efac { stub_C_00b6efac(); virtual ~stub_C_00b6efac(); };
struct Rx_00b6efac { int z[4]; int a, b; };
struct Op_00b6efac { Rx_00b6efac* p; Op_00b6efac(Rx_00b6efac* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b6efac(const Op_00b6efac& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b6efac() { if (p) { fn_00b2decc(p); p = 0; } } };
struct Of_00b6efac { void* p; int n; Of_00b6efac(const Of_00b6efac& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b6efac() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b6efac> struct Ar_00b6efac { u32 cap; u32 n; T_00b6efac** d; Ar_00b6efac() : cap(0), n(0), d(0) {} ~Ar_00b6efac() { if (d) { for (u32 i = 0; i < n; i++) { T_00b6efac*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } };
template <int K> struct Kt_00b6efac { char c[K]; };
template <class T_00b6efac> struct Pn_00b6efac { T_00b6efac* p; u32 n; void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00b6efac)); p = 0; if (m) p = (T_00b6efac*)fn_00b2e4dc(m * sizeof(T_00b6efac), 16); n = m; } void al(u32 m) { p = (T_00b6efac*)fn_00b2e4dc(m * sizeof(T_00b6efac), 16); n = m; } Pn_00b6efac() : p(0), n(0) {} Pn_00b6efac(u32 m) : p(0), n(0) { if (m) { p = (T_00b6efac*)fn_00b2e4dc(m * sizeof(T_00b6efac), 16); n = m; } } ~Pn_00b6efac() { if (p) fn_00b2e380(p, n * sizeof(T_00b6efac)); p = 0; n = 0; } T_00b6efac& operator[](int i) { return p[i]; } };
struct Nd_00b6efac { char z[8]; char nm[4]; };
struct Tb_00b6efac { int z[7]; int n; Nd_00b6efac** v; };
struct Sr_00b6efac { int z[2]; Tb_00b6efac* t; };
struct Y_00b6efac;
extern "C" int fn_00b0af38(Y_00b6efac*, char*);
struct T_00b6efac : stub_C_00b6efac { int z; Pn_00b6efac<int> a; T_00b6efac(Sr_00b6efac* s, Y_00b6efac* y); virtual ~T_00b6efac(); };
T_00b6efac::T_00b6efac(Sr_00b6efac* s, Y_00b6efac* y) { u32 n = s->t->n; a.rs(n); for (u32 i = 0; i < n; i++) { int k = fn_00b0af38(y, s->t->v[i]->nm); if (k == -1) a[i] = n; else a[i] = k; } }
// as ._ZN10T_00b6efacC1EP11Sr_00b6efacP10Y_00b6efac 00b6efac
