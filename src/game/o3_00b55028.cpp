extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); }
struct stub_C_00b55028 { stub_C_00b55028(); virtual ~stub_C_00b55028(); };
struct Rx_00b55028 { int z[4]; int a, b; };
struct Op_00b55028 { Rx_00b55028* p; Op_00b55028(Rx_00b55028* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b55028(const Op_00b55028& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b55028() { if (p) { fn_00b2decc(p); p = 0; } } };
struct Of_00b55028 { void* p; int n; Of_00b55028(const Of_00b55028& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b55028() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b55028> struct Ar_00b55028 { u32 cap; u32 n; T_00b55028** d; Ar_00b55028() : cap(0), n(0), d(0) {} ~Ar_00b55028() { if (d) { for (u32 i = 0; i < n; i++) { T_00b55028*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } };
template <int K> struct Kt_00b55028 { char c[K]; };
template <class T_00b55028> struct Pn_00b55028 { T_00b55028* p; u32 n; void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00b55028)); p = 0; if (m) p = (T_00b55028*)fn_00b2e4dc(m * sizeof(T_00b55028), 16); n = m; } void cp(const T_00b55028* s) { for (u32 i = 0; i < n; i++) p[i] = s[i]; } void al(u32 m) { p = (T_00b55028*)fn_00b2e4dc(m * sizeof(T_00b55028), 16); n = m; } Pn_00b55028() : p(0), n(0) {} Pn_00b55028(u32 m) : p(0), n(0) { rs(m); } Pn_00b55028(int, u32 m) : p(0), n(0) { if (m) { p = (T_00b55028*)fn_00b2e4dc(m * sizeof(T_00b55028), 16); n = m; } } ~Pn_00b55028() { if (p) fn_00b2e380(p, n * sizeof(T_00b55028)); p = 0; n = 0; } T_00b55028& operator[](int i) { return p[i]; } };
struct S8_00b55028 { u16 a, b, c, d; };
struct L0_00b55028 : stub_C_00b55028 { virtual ~L0_00b55028() {} };
struct L1_00b55028 : L0_00b55028 { int z; int w; Op_00b55028 h; L1_00b55028(Rx_00b55028* p, int v) : w(v), h(p) {} virtual ~L1_00b55028() {} };
struct T_00b55028 : L1_00b55028 { Pn_00b55028<S8_00b55028> a; T_00b55028(Rx_00b55028* p, int, int v, const S8_00b55028* s, int n); virtual ~T_00b55028(); };
T_00b55028::T_00b55028(Rx_00b55028* p, int, int v, const S8_00b55028* s, int n) : L1_00b55028(p, v) , a(n) { for (u32 i = 0; i < (u32)n; i++) a[i] = s[i]; }
// as ._ZN10T_00b55028C1EP11Rx_00b55028iiPK11S8_00b55028i 00b55028
