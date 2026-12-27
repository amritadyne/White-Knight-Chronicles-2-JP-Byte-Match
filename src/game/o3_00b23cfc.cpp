#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C_00b23cfc { int rc; stub_C_00b23cfc(); virtual ~stub_C_00b23cfc(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00b23cfc;
struct Op_00b23cfc { Rx_00b23cfc* p; Op_00b23cfc(Rx_00b23cfc* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b23cfc() : p(0) {} Op_00b23cfc(const Op_00b23cfc& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b23cfc() { if (p) { fn_00b2decc(p); p = 0; } } Op_00b23cfc& operator=(const Op_00b23cfc& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00b23cfc { void* p; int n; Of_00b23cfc(const Of_00b23cfc& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b23cfc() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b23cfc> struct Ar_00b23cfc { u32 cap; u32 n; T_00b23cfc* d; Ar_00b23cfc() { cap = 0; n = 0; d = 0; } ~Ar_00b23cfc() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00b23cfc(); fn_00b2e380(d, cap * sizeof(T_00b23cfc)); d = 0; cap = 0; n = 0; } } T_00b23cfc& operator[](int i) { return d[i]; } };
template <class T_00b23cfc> struct Pn_00b23cfc { T_00b23cfc* p; u32 n; Pn_00b23cfc() : p(0), n(0) {} ~Pn_00b23cfc() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00b23cfc)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00b23cfc)); p = 0; n = 0; if (m) { p = (T_00b23cfc*)fn_00b2e4dc(m * sizeof(T_00b23cfc), 16); n = m; } } T_00b23cfc& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00b23cfc { char c[K]; };
struct Bf_00b23cfc { void set(char* q, u32 m) { clr(); p = q; n = m; } void clr() { char* z = p; u32 y = n; if (z && y) fn_00b2e380(z, y); } void asg(const char* s) { if (s) { u32 m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (q) { fn_00bc87a0(q, s); set(q, m); } } } u32 n; char* p; Bf_00b23cfc() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00b23cfc(const char* s) : n(0) { p = dup(s, n); } ~Bf_00b23cfc() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
typedef __attribute__((altivec(vector__))) float Qd;
struct Vx_00b23cfc { Qd q; Vx_00b23cfc() {} Vx_00b23cfc(float x, float y, float z) { ((float*)this)[0] = x; ((float*)this)[1] = y; ((float*)this)[2] = z; } void z2() { Qd k = {0, 0, 0, 0}; q = k; } };
template <class T_00b23cfc> struct Aq_00b23cfc { T_00b23cfc* d; u32 n; u32 cap; Aq_00b23cfc() { d = 0; n = 0; cap = 0; } ~Aq_00b23cfc(); };
template <class T_00b23cfc> struct Ap_00b23cfc { u32 a; u32 n; T_00b23cfc* d; Ap_00b23cfc() : a(0), n(0), d(0) {} ~Ap_00b23cfc(); };
template <class T_00b23cfc> struct Au_00b23cfc { u32 a; u32 n; T_00b23cfc* d; Au_00b23cfc() { d = 0; a = 0; n = 0; } ~Au_00b23cfc(); };
struct P2_00b23cfc { int a, b; P2_00b23cfc() : a(0), b(0) {} ~P2_00b23cfc(); }; struct P3_00b23cfc { int a, b; P3_00b23cfc() : a(0), b(0) {} };
struct Am_00b23cfc : stub_C_00b23cfc { Bf_00b23cfc b; Am_00b23cfc() {} };
struct A0_00b23cfc : Am_00b23cfc { A0_00b23cfc() {} virtual ~A0_00b23cfc() {} };
struct B0_00b23cfc : A0_00b23cfc { int f10, f14; Ar_00b23cfc<int> a18; B0_00b23cfc() : f10(0), f14(0) {} virtual ~B0_00b23cfc() {} };
struct Cv_00b23cfc : B0_00b23cfc { int f36, f40, f44, f48, f52; Cv_00b23cfc(); virtual ~Cv_00b23cfc(); void i1() volatile {  } void i2() volatile {  } void i3() volatile { f36 = 0; f52 = 0; f40 = 0; f44 = 0; f48 = 0; } };
Cv_00b23cfc::Cv_00b23cfc() { i1(); i2(); i3(); }
// as ._ZN11Cv_00b23cfcC1Ev 00b23cfc
