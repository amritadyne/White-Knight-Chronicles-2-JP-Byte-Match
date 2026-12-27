extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); }
struct stub_C_00b51a60 { stub_C_00b51a60(); virtual ~stub_C_00b51a60(); };
struct Rx_00b51a60 { int z[4]; int a, b; };
struct Op_00b51a60 { Rx_00b51a60* p; Op_00b51a60(Rx_00b51a60* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b51a60(const Op_00b51a60& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b51a60() { if (p) { fn_00b2decc(p); p = 0; } } };
struct Of_00b51a60 { void* p; int n; Of_00b51a60(const Of_00b51a60& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b51a60() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b51a60> struct Ar_00b51a60 { u32 cap; u32 n; T_00b51a60** d; Ar_00b51a60() : cap(0), n(0), d(0) {} ~Ar_00b51a60() { if (d) { for (u32 i = 0; i < n; i++) { T_00b51a60*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } };
template <int K> struct Kt_00b51a60 { char c[K]; };
template <class T_00b51a60> struct Pn_00b51a60 { T_00b51a60* p; u32 n; Pn_00b51a60() : p(0), n(0) {} Pn_00b51a60(u32 m) : p(0), n(0) { if (m) { p = (T_00b51a60*)fn_00b2e4dc(m * sizeof(T_00b51a60), 16); n = m; } } ~Pn_00b51a60() { if (p) fn_00b2e380(p, n * sizeof(T_00b51a60)); p = 0; n = 0; } T_00b51a60& operator[](int i) { return p[i]; } };
struct L0_00b51a60 : stub_C_00b51a60 { virtual ~L0_00b51a60() {} };
struct L1_00b51a60 : L0_00b51a60 { int z; Op_00b51a60 h; L1_00b51a60(Rx_00b51a60* p) : h(p) {} virtual ~L1_00b51a60() {} };
struct T_00b51a60 : L1_00b51a60 { T_00b51a60(Rx_00b51a60* p) : L1_00b51a60(p) {} virtual ~T_00b51a60(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
T_00b51a60* mk(int, Rx_00b51a60* p) { return new T_00b51a60(p); }
// as ._Z2mkiP11Rx_00b51a60 00b51a60
