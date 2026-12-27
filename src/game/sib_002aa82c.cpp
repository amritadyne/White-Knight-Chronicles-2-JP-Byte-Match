extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C_002aa82c { int rc; stub_C_002aa82c(); virtual ~stub_C_002aa82c(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_002aa82c;
struct Op_002aa82c { Rx_002aa82c* p; Op_002aa82c(Rx_002aa82c* q) : p(q) { if (p) fn_00b2df78(p); } Op_002aa82c() : p(0) {} Op_002aa82c(const Op_002aa82c& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_002aa82c() { if (p) { fn_00b2decc(p); p = 0; } } Op_002aa82c& operator=(const Op_002aa82c& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_002aa82c { void* p; int n; Of_002aa82c(const Of_002aa82c& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_002aa82c() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_002aa82c> struct Ar_002aa82c { u32 cap; u32 n; T_002aa82c* d; Ar_002aa82c() { cap = 0; n = 0; d = 0; } ~Ar_002aa82c() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_002aa82c(); fn_00b2e380(d, cap * sizeof(T_002aa82c)); d = 0; cap = 0; n = 0; } } T_002aa82c& operator[](int i) { return d[i]; } };
template <class T_002aa82c> struct Pn_002aa82c { T_002aa82c* p; u32 n; Pn_002aa82c() : p(0), n(0) {} ~Pn_002aa82c() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_002aa82c)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_002aa82c)); p = 0; n = 0; if (m) { p = (T_002aa82c*)fn_00b2e4dc(m * sizeof(T_002aa82c), 16); n = m; } } T_002aa82c& operator[](int i) { return p[i]; } };
template <int K> struct Kt_002aa82c { char c[K]; };
struct Bf_002aa82c { void set(char* q, u32 m) { clr(); p = q; n = m; } void clr() { char* z = p; u32 y = n; if (z && y) fn_00b2e380(z, y); } void asg(const char* s) { if (s) { u32 m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (q) { fn_00bc87a0(q, s); set(q, m); } } } u32 n; char* p; Bf_002aa82c() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_002aa82c(const char* s) : n(0) { p = dup(s, n); } ~Bf_002aa82c() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
typedef __attribute__((altivec(vector__))) float Qd;
struct Vx_002aa82c { Qd q; Vx_002aa82c() {} Vx_002aa82c(float x, float y, float z) { ((float*)this)[0] = x; ((float*)this)[1] = y; ((float*)this)[2] = z; } void z2() { Qd k = {0, 0, 0, 0}; q = k; } };
struct A0_002aa82c : stub_C_002aa82c { A0_002aa82c() {} virtual ~A0_002aa82c() {} };
struct B0_002aa82c : A0_002aa82c { B0_002aa82c() {} virtual ~B0_002aa82c() {} };
struct Cv_002aa82c : B0_002aa82c { Cv_002aa82c(); virtual ~Cv_002aa82c(); };
Cv_002aa82c::Cv_002aa82c() {}
