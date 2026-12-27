extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); }
struct stub_C_00b6d6ac { stub_C_00b6d6ac(); virtual ~stub_C_00b6d6ac(); };
struct Rx_00b6d6ac { int z[4]; u32 a, b; };
struct Op_00b6d6ac { Rx_00b6d6ac* p; Op_00b6d6ac(Rx_00b6d6ac* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b6d6ac(const Op_00b6d6ac& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b6d6ac() { if (p) { fn_00b2decc(p); p = 0; } } };
struct Of_00b6d6ac { void* p; int n; Of_00b6d6ac(const Of_00b6d6ac& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b6d6ac() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b6d6ac> struct Ar_00b6d6ac { u32 cap; u32 n; T_00b6d6ac** d; Ar_00b6d6ac() : cap(0), n(0), d(0) {} ~Ar_00b6d6ac() { if (d) { for (u32 i = 0; i < n; i++) { T_00b6d6ac*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } };
template <int K> struct Kt_00b6d6ac { char c[K]; };
template <class T_00b6d6ac> struct Pn_00b6d6ac { T_00b6d6ac* p; u32 n; void al(u32 m) { p = (T_00b6d6ac*)fn_00b2e4dc(m * sizeof(T_00b6d6ac), 16); n = m; } Pn_00b6d6ac() : p(0), n(0) {} Pn_00b6d6ac(u32 m) : p(0), n(0) { if (m) { p = (T_00b6d6ac*)fn_00b2e4dc(m * sizeof(T_00b6d6ac), 16); n = m; } } ~Pn_00b6d6ac() { if (p) fn_00b2e380(p, n * sizeof(T_00b6d6ac)); p = 0; n = 0; } T_00b6d6ac& operator[](int i) { return p[i]; } };
struct L1_00b6d6ac : stub_C_00b6d6ac { virtual ~L1_00b6d6ac() {} };
struct T_00b6d6ac : L1_00b6d6ac { int z; Op_00b6d6ac h; int y; float a, b; T_00b6d6ac(Rx_00b6d6ac* o); virtual ~T_00b6d6ac(); };
T_00b6d6ac::T_00b6d6ac(Rx_00b6d6ac* o) : h(o) { a = (float)o->a; b = (float)o->b; }
// as ._ZN10T_00b6d6acC1EP11Rx_00b6d6ac 00b6d6ac
