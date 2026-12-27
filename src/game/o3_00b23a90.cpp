#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C_00b23a90 { int rc; stub_C_00b23a90(); virtual ~stub_C_00b23a90(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00b23a90;
struct Op_00b23a90 { Rx_00b23a90* p; Op_00b23a90(Rx_00b23a90* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b23a90() : p(0) {} Op_00b23a90(const Op_00b23a90& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b23a90() { if (p) { fn_00b2decc(p); p = 0; } } Op_00b23a90& operator=(const Op_00b23a90& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00b23a90 { void* p; int n; Of_00b23a90(const Of_00b23a90& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b23a90() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b23a90> struct Ar_00b23a90 { u32 cap; u32 n; T_00b23a90* d; Ar_00b23a90() { cap = 0; n = 0; d = 0; } ~Ar_00b23a90() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00b23a90(); fn_00b2e380(d, cap * sizeof(T_00b23a90)); d = 0; cap = 0; n = 0; } } T_00b23a90& operator[](int i) { return d[i]; } };
template <class T_00b23a90> struct Pn_00b23a90 { T_00b23a90* p; u32 n; Pn_00b23a90() : p(0), n(0) {} ~Pn_00b23a90() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00b23a90)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00b23a90)); p = 0; n = 0; if (m) { p = (T_00b23a90*)fn_00b2e4dc(m * sizeof(T_00b23a90), 16); n = m; } } T_00b23a90& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00b23a90 { char c[K]; };
struct Bf_00b23a90 { void set(char* q, u32 m) { clr(); p = q; n = m; } void clr() { char* z = p; u32 y = n; if (z && y) fn_00b2e380(z, y); } void asg(const char* s) { if (s) { u32 m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (q) { fn_00bc87a0(q, s); set(q, m); } } } u32 n; char* p; Bf_00b23a90() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00b23a90(const char* s) : n(0) { p = dup(s, n); } ~Bf_00b23a90() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
typedef __attribute__((altivec(vector__))) float Qd;
struct Vx_00b23a90 { Qd q; Vx_00b23a90() {} Vx_00b23a90(float x, float y, float z) { ((float*)this)[0] = x; ((float*)this)[1] = y; ((float*)this)[2] = z; } void z2() { Qd k = {0, 0, 0, 0}; q = k; } };
template <class T_00b23a90> struct Aq_00b23a90 { T_00b23a90* d; u32 n; u32 cap; Aq_00b23a90() { d = 0; n = 0; cap = 0; } ~Aq_00b23a90(); };
template <class T_00b23a90> struct Ap_00b23a90 { u32 a; u32 n; T_00b23a90* d; Ap_00b23a90() : a(0), n(0), d(0) {} ~Ap_00b23a90(); };
template <class T_00b23a90> struct Au_00b23a90 { u32 a; u32 n; T_00b23a90* d; Au_00b23a90() { d = 0; a = 0; n = 0; } ~Au_00b23a90(); };
struct P2_00b23a90 { int a, b; P2_00b23a90() : a(0), b(0) {} ~P2_00b23a90(); }; struct P3_00b23a90 { int a, b; P3_00b23a90() : a(0), b(0) {} };
struct Am_00b23a90 : stub_C_00b23a90 { Bf_00b23a90 b; Am_00b23a90() {} };
struct A0_00b23a90 : Am_00b23a90 { A0_00b23a90() {} virtual ~A0_00b23a90() {} };
struct B0_00b23a90 : A0_00b23a90 { int f10, f14; Ar_00b23a90<int> a18; B0_00b23a90() : f10(0), f14(0) {} virtual ~B0_00b23a90() {} };
struct Cv_00b23a90 : B0_00b23a90 { mutable int f36, f40, f44, f48, f52; Cv_00b23a90(); virtual ~Cv_00b23a90(); void ini() volatile { f36 = 0; f52 = 0; f40 = 0; f44 = 0; f48 = 0; } };
Cv_00b23a90::Cv_00b23a90() {  ini(); }
// as ._ZN11Cv_00b23a90C1Ev 00b23a90
