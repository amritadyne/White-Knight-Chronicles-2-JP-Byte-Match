extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C_00aec83c { int rc; stub_C_00aec83c(); virtual ~stub_C_00aec83c(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00aec83c;
struct Op_00aec83c { Rx_00aec83c* p; Op_00aec83c(Rx_00aec83c* q) : p(q) { if (p) fn_00b2df78(p); } Op_00aec83c() : p(0) {} Op_00aec83c(const Op_00aec83c& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00aec83c() { if (p) { fn_00b2decc(p); p = 0; } } Op_00aec83c& operator=(const Op_00aec83c& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00aec83c { void* p; int n; Of_00aec83c(const Of_00aec83c& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00aec83c() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00aec83c> struct Ar_00aec83c { u32 cap; u32 n; T_00aec83c* d; Ar_00aec83c() { cap = 0; n = 0; d = 0; } ~Ar_00aec83c() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00aec83c(); fn_00b2e380(d, cap * sizeof(T_00aec83c)); d = 0; cap = 0; n = 0; } } T_00aec83c& operator[](int i) { return d[i]; } };
template <class T_00aec83c> struct Pn_00aec83c { T_00aec83c* p; u32 n; Pn_00aec83c() : p(0), n(0) {} ~Pn_00aec83c() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00aec83c)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00aec83c)); p = 0; n = 0; if (m) { p = (T_00aec83c*)fn_00b2e4dc(m * sizeof(T_00aec83c), 16); n = m; } } T_00aec83c& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00aec83c { char c[K]; };
struct Bf_00aec83c { void set(char* q, u32 m) { clr(); p = q; n = m; } void clr() { char* z = p; u32 y = n; if (z && y) fn_00b2e380(z, y); } void asg(const char* s) { if (s) { u32 m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (q) { fn_00bc87a0(q, s); set(q, m); } } } u32 n; char* p; Bf_00aec83c() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00aec83c(const char* s) : n(0) { p = dup(s, n); } ~Bf_00aec83c() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
typedef __attribute__((altivec(vector__))) float Qd;
struct Vx_00aec83c { Qd q; Vx_00aec83c() {} Vx_00aec83c(float x, float y, float z) { ((float*)this)[0] = x; ((float*)this)[1] = y; ((float*)this)[2] = z; } void z2() { Qd k = {0, 0, 0, 0}; q = k; } };
template <class T_00aec83c> struct Aq_00aec83c { T_00aec83c* d; u32 n; u32 cap; Aq_00aec83c() { d = 0; n = 0; cap = 0; } ~Aq_00aec83c(); };
template <class T_00aec83c> struct Ap_00aec83c { u32 a; u32 n; T_00aec83c* d; Ap_00aec83c() : a(0), n(0), d(0) {} ~Ap_00aec83c(); };
template <class T_00aec83c> struct Au_00aec83c { u32 a; u32 n; T_00aec83c* d; Au_00aec83c() { d = 0; a = 0; n = 0; } ~Au_00aec83c(); };
struct P2_00aec83c { int a, b; P2_00aec83c() : a(0), b(0) {} ~P2_00aec83c(); }; struct P3_00aec83c { int a, b; P3_00aec83c() : a(0), b(0) {} };
struct Cv_00aec83c : stub_C_00aec83c { Ar_00aec83c<int> a8; bool f14; Cv_00aec83c(); virtual ~Cv_00aec83c(); };
Cv_00aec83c::Cv_00aec83c() : f14(0) {}
// as ._ZN11Cv_00aec83cC1Ev 00aec83c
