extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C_002aaba4 { int rc; stub_C_002aaba4(); virtual ~stub_C_002aaba4(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_002aaba4;
struct Op_002aaba4 { Rx_002aaba4* p; Op_002aaba4(Rx_002aaba4* q) : p(q) { if (p) fn_00b2df78(p); } Op_002aaba4() : p(0) {} Op_002aaba4(const Op_002aaba4& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_002aaba4() { if (p) { fn_00b2decc(p); p = 0; } } Op_002aaba4& operator=(const Op_002aaba4& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_002aaba4 { void* p; int n; Of_002aaba4(const Of_002aaba4& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_002aaba4() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_002aaba4> struct Ar_002aaba4 { u32 cap; u32 n; T_002aaba4* d; Ar_002aaba4() { cap = 0; n = 0; d = 0; } ~Ar_002aaba4() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_002aaba4(); fn_00b2e380(d, cap * sizeof(T_002aaba4)); d = 0; cap = 0; n = 0; } } T_002aaba4& operator[](int i) { return d[i]; } };
template <class T_002aaba4> struct Pn_002aaba4 { T_002aaba4* p; u32 n; Pn_002aaba4() : p(0), n(0) {} ~Pn_002aaba4() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_002aaba4)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_002aaba4)); p = 0; n = 0; if (m) { p = (T_002aaba4*)fn_00b2e4dc(m * sizeof(T_002aaba4), 16); n = m; } } T_002aaba4& operator[](int i) { return p[i]; } };
template <int K> struct Kt_002aaba4 { char c[K]; };
struct Bf_002aaba4 { void set(char* q, u32 m) { clr(); p = q; n = m; } void clr() { char* z = p; u32 y = n; if (z && y) fn_00b2e380(z, y); } void asg(const char* s) { if (s) { u32 m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (q) { fn_00bc87a0(q, s); set(q, m); } } } u32 n; char* p; Bf_002aaba4() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_002aaba4(const char* s) : n(0) { p = dup(s, n); } ~Bf_002aaba4() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
typedef __attribute__((altivec(vector__))) float Qd;
struct Vx_002aaba4 { Qd q; Vx_002aaba4() {} Vx_002aaba4(float x, float y, float z) { ((float*)this)[0] = x; ((float*)this)[1] = y; ((float*)this)[2] = z; } void z2() { Qd k = {0, 0, 0, 0}; q = k; } };
struct A0_002aaba4 : stub_C_002aaba4 { A0_002aaba4() {} virtual ~A0_002aaba4() {} };
struct B0_002aaba4 : A0_002aaba4 { B0_002aaba4() {} virtual ~B0_002aaba4() {} };
struct Cv_002aaba4 : B0_002aaba4 { Cv_002aaba4(); virtual ~Cv_002aaba4(); };
Cv_002aaba4::Cv_002aaba4() {}
