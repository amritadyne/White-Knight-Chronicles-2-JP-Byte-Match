extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); }
struct stub_C_00b51bfc { stub_C_00b51bfc(); virtual ~stub_C_00b51bfc(); };
struct Rx_00b51bfc { int z[4]; int a, b; };
struct Op_00b51bfc { Rx_00b51bfc* p; Op_00b51bfc(Rx_00b51bfc* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b51bfc(const Op_00b51bfc& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b51bfc() { if (p) { fn_00b2decc(p); p = 0; } } };
struct Of_00b51bfc { void* p; int n; Of_00b51bfc(const Of_00b51bfc& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b51bfc() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b51bfc> struct Ar_00b51bfc { u32 cap; u32 n; T_00b51bfc** d; Ar_00b51bfc() : cap(0), n(0), d(0) {} ~Ar_00b51bfc() { if (d) { for (u32 i = 0; i < n; i++) { T_00b51bfc*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } };
template <int K> struct Kt_00b51bfc { char c[K]; };
template <class T_00b51bfc> struct Pn_00b51bfc { T_00b51bfc* p; u32 n; Pn_00b51bfc() : p(0), n(0) {} Pn_00b51bfc(u32 m) : p(0), n(0) { if (m) { p = (T_00b51bfc*)fn_00b2e4dc(m * sizeof(T_00b51bfc), 16); n = m; } } ~Pn_00b51bfc() { if (p) fn_00b2e380(p, n * sizeof(T_00b51bfc)); p = 0; n = 0; } T_00b51bfc& operator[](int i) { return p[i]; } };
struct L0_00b51bfc : stub_C_00b51bfc { virtual ~L0_00b51bfc() {} };
struct L1_00b51bfc : L0_00b51bfc { int z; Op_00b51bfc h; L1_00b51bfc(Rx_00b51bfc* p) : h(p) {} virtual ~L1_00b51bfc() {} };
struct T_00b51bfc : L1_00b51bfc { T_00b51bfc(Rx_00b51bfc* p); virtual ~T_00b51bfc(); };
T_00b51bfc::T_00b51bfc(Rx_00b51bfc* p) : L1_00b51bfc(p) {}
// as ._ZN10T_00b51bfcC1EP11Rx_00b51bfc 00b51bfc
