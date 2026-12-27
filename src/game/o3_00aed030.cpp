extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32); int fn_00bc8710(const char*); void fn_00bc87a0(char*, const char*); }
struct stub_C_00aed030 { stub_C_00aed030(); virtual ~stub_C_00aed030(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00aed030;
struct Op_00aed030 { Rx_00aed030* p; Op_00aed030(Rx_00aed030* q) : p(q) { if (p) fn_00b2df78(p); } Op_00aed030() : p(0) {} Op_00aed030(const Op_00aed030& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00aed030() { if (p) { fn_00b2decc(p); p = 0; } } Op_00aed030& operator=(const Op_00aed030& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00aed030 { void* p; int n; Of_00aed030(const Of_00aed030& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00aed030() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00aed030> struct Ar_00aed030 { u32 cap; u32 n; T_00aed030* d; Ar_00aed030() : cap(0), n(0), d(0) {} ~Ar_00aed030() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00aed030(); fn_00b2e380(d, cap * sizeof(T_00aed030)); d = 0; cap = 0; n = 0; } } T_00aed030& operator[](int i) { return d[i]; } };
template <class T_00aed030> struct Pn_00aed030 { T_00aed030* p; u32 n; Pn_00aed030() : p(0), n(0) {} ~Pn_00aed030() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00aed030)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00aed030)); p = 0; n = 0; if (m) { p = (T_00aed030*)fn_00b2e4dc(m * sizeof(T_00aed030), 16); n = m; } } T_00aed030& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00aed030 { char c[K]; };
struct Bf_00aed030 { u32 n; char* p; Bf_00aed030() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00aed030(const char* s) : n(0) { p = dup(s, n); } ~Bf_00aed030() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct T_00aed030 { int z[22]; int k; Pn_00aed030<int> a; };
void f_00aed030(T_00aed030* t) { t->a.rs(32768); t->k = 0; }
// as ._Z10f_00aed030P10T_00aed030 00aed030
