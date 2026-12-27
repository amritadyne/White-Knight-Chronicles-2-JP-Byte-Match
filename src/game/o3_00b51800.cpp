extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); }
struct stub_C_00b51800 { stub_C_00b51800(); virtual ~stub_C_00b51800(); };
struct Rx_00b51800 { int z[4]; int a, b; };
struct Op_00b51800 { Rx_00b51800* p; Op_00b51800(Rx_00b51800* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b51800(const Op_00b51800& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b51800() { if (p) { fn_00b2decc(p); p = 0; } } };
struct Of_00b51800 { void* p; int n; Of_00b51800(const Of_00b51800& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b51800() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b51800> struct Ar_00b51800 { u32 cap; u32 n; T_00b51800** d; Ar_00b51800() : cap(0), n(0), d(0) {} ~Ar_00b51800() { if (d) { for (u32 i = 0; i < n; i++) { T_00b51800*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } };
template <int K> struct Kt_00b51800 { char c[K]; };
template <class T_00b51800> struct Pn_00b51800 { T_00b51800* p; u32 n; void al(u32 m) { p = (T_00b51800*)fn_00b2e4dc(m * sizeof(T_00b51800), 16); n = m; } Pn_00b51800() : p(0), n(0) {} Pn_00b51800(u32 m) : p(0), n(0) { if (m) { p = (T_00b51800*)fn_00b2e4dc(m * sizeof(T_00b51800), 16); n = m; } } ~Pn_00b51800() { if (p) fn_00b2e380(p, n * sizeof(T_00b51800)); p = 0; n = 0; } T_00b51800& operator[](int i) { return p[i]; } };
struct Q_00b51800 { int a; Op_00b51800 p; Q_00b51800(const Q_00b51800& o) : a(o.a), p(o.p) {} };
struct L0_00b51800 : stub_C_00b51800 { virtual ~L0_00b51800() {} };
struct L1_00b51800 : L0_00b51800 { int z; Q_00b51800 h; L1_00b51800(Q_00b51800 q) : h(q) {} virtual ~L1_00b51800() {} };
struct T_00b51800 : L1_00b51800 { T_00b51800(const Q_00b51800& p); virtual ~T_00b51800(); };
T_00b51800::T_00b51800(const Q_00b51800& p) : L1_00b51800(p) {}
// as ._ZN10T_00b51800C1ERK10Q_00b51800 00b51800
