extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); }
struct stub_C_00b263d8 { stub_C_00b263d8(); virtual ~stub_C_00b263d8(); };
struct Rx_00b263d8 { int z[4]; int a, b; };
struct Op_00b263d8 { Rx_00b263d8* p; Op_00b263d8(Rx_00b263d8* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b263d8(const Op_00b263d8& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b263d8() { if (p) { fn_00b2decc(p); p = 0; } } };
struct Of_00b263d8 { void* p; int n; Of_00b263d8(const Of_00b263d8& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b263d8() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b263d8> struct Ar_00b263d8 { u32 cap; u32 n; T_00b263d8** d; Ar_00b263d8() : cap(0), n(0), d(0) {} ~Ar_00b263d8() { if (d) { for (u32 i = 0; i < n; i++) { T_00b263d8*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } };
template <int K> struct Kt_00b263d8 { char c[K]; };
template <class T_00b263d8> struct Pn_00b263d8 { T_00b263d8* p; u32 n; Pn_00b263d8() : p(0), n(0) {} Pn_00b263d8(u32 m) : p(0), n(0) { if (m) { p = (T_00b263d8*)fn_00b2e4dc(m * sizeof(T_00b263d8), 16); n = m; } } ~Pn_00b263d8() { if (p) fn_00b2e380(p, n * sizeof(T_00b263d8)); p = 0; n = 0; } T_00b263d8& operator[](int i) { return p[i]; } };
struct L1_00b263d8 : stub_C_00b263d8 { virtual ~L1_00b263d8() {} };
struct T_00b263d8 : L1_00b263d8 { int z; Of_00b263d8 f; Op_00b263d8 h; T_00b263d8(const Op_00b263d8& o, const Of_00b263d8& g); virtual ~T_00b263d8(); };
T_00b263d8::T_00b263d8(const Op_00b263d8& o, const Of_00b263d8& g) : f(g), h(o) {}
// as ._ZN10T_00b263d8C1ERK11Op_00b263d8RK11Of_00b263d8 00b263d8
