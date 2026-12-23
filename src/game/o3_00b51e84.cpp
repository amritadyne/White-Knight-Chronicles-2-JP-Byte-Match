extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); }
struct stub_C_00b51e84 { stub_C_00b51e84(); virtual ~stub_C_00b51e84(); };
struct Rx_00b51e84 { int z[4]; int a, b; };
struct Op_00b51e84 { Rx_00b51e84* p; Op_00b51e84(Rx_00b51e84* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b51e84(const Op_00b51e84& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b51e84() { if (p) { fn_00b2decc(p); p = 0; } } };
struct Of_00b51e84 { void* p; int n; Of_00b51e84(const Of_00b51e84& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b51e84() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b51e84> struct Ar_00b51e84 { u32 cap; u32 n; T_00b51e84** d; Ar_00b51e84() : cap(0), n(0), d(0) {} ~Ar_00b51e84() { if (d) { for (u32 i = 0; i < n; i++) { T_00b51e84*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } };
template <int K> struct Kt_00b51e84 { char c[K]; };
template <class T_00b51e84> struct Pn_00b51e84 { T_00b51e84* p; u32 n; Pn_00b51e84() : p(0), n(0) {} Pn_00b51e84(u32 m) : p(0), n(0) { if (m) { p = (T_00b51e84*)fn_00b2e4dc(m * sizeof(T_00b51e84), 16); n = m; } } ~Pn_00b51e84() { if (p) fn_00b2e380(p, n * sizeof(T_00b51e84)); p = 0; n = 0; } T_00b51e84& operator[](int i) { return p[i]; } };
struct L0_00b51e84 : stub_C_00b51e84 { virtual ~L0_00b51e84() {} };
struct L1_00b51e84 : L0_00b51e84 { int z; Op_00b51e84 h; L1_00b51e84(Rx_00b51e84* p) : h(p) {} virtual ~L1_00b51e84() {} };
struct T_00b51e84 : L1_00b51e84 { T_00b51e84(Rx_00b51e84* p); virtual ~T_00b51e84(); };
T_00b51e84::T_00b51e84(Rx_00b51e84* p) : L1_00b51e84(p) {}
// as ._ZN10T_00b51e84C1EP11Rx_00b51e84 00b51e84
