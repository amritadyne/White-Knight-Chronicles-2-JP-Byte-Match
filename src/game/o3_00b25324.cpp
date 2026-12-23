extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); }
struct stub_C_00b25324 { stub_C_00b25324(); virtual ~stub_C_00b25324(); };
struct Rx_00b25324 { int z[4]; int a, b; };
struct Op_00b25324 { Rx_00b25324* p; Op_00b25324(Rx_00b25324* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b25324(const Op_00b25324& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b25324() { if (p) { fn_00b2decc(p); p = 0; } } };
struct Of_00b25324 { void* p; int n; Of_00b25324(const Of_00b25324& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b25324() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b25324> struct Ar_00b25324 { u32 cap; u32 n; T_00b25324** d; Ar_00b25324() : cap(0), n(0), d(0) {} ~Ar_00b25324() { if (d) { for (u32 i = 0; i < n; i++) { T_00b25324*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } };
template <int K> struct Kt_00b25324 { char c[K]; };
template <class T_00b25324> struct Pn_00b25324 { T_00b25324* p; u32 n; Pn_00b25324() : p(0), n(0) {} Pn_00b25324(u32 m) : p(0), n(0) { if (m) { p = (T_00b25324*)fn_00b2e4dc(m * sizeof(T_00b25324), 16); n = m; } } ~Pn_00b25324() { if (p) fn_00b2e380(p, n * sizeof(T_00b25324)); p = 0; n = 0; } T_00b25324& operator[](int i) { return p[i]; } };
struct L1_00b25324 : stub_C_00b25324 { virtual ~L1_00b25324() {} };
struct T_00b25324 : L1_00b25324 { int z; Op_00b25324 h; Ar_00b25324<void> a; T_00b25324(const Op_00b25324& o); virtual ~T_00b25324(); };
T_00b25324::T_00b25324(const Op_00b25324& o) : h(o) {}
// as ._ZN10T_00b25324C1ERK11Op_00b25324 00b25324
