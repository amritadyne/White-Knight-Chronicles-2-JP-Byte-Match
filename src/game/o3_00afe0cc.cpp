extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32); int fn_00bc8710(const char*); void fn_00bc87a0(char*, const char*); }
struct stub_C_00afe0cc { stub_C_00afe0cc(); virtual ~stub_C_00afe0cc(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00afe0cc;
struct Op_00afe0cc { Rx_00afe0cc* p; Op_00afe0cc(Rx_00afe0cc* q) : p(q) { if (p) fn_00b2df78(p); } Op_00afe0cc() : p(0) {} Op_00afe0cc(const Op_00afe0cc& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00afe0cc() { if (p) { fn_00b2decc(p); p = 0; } } Op_00afe0cc& operator=(const Op_00afe0cc& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00afe0cc { void* p; int n; Of_00afe0cc(const Of_00afe0cc& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00afe0cc() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00afe0cc> struct Ar_00afe0cc { u32 cap; u32 n; T_00afe0cc* d; Ar_00afe0cc() : cap(0), n(0), d(0) {} ~Ar_00afe0cc() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00afe0cc(); fn_00b2e380(d, cap * sizeof(T_00afe0cc)); d = 0; cap = 0; n = 0; } } T_00afe0cc& operator[](int i) { return d[i]; } };
template <class T_00afe0cc> struct Pn_00afe0cc { T_00afe0cc* p; u32 n; Pn_00afe0cc() : p(0), n(0) {} ~Pn_00afe0cc() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00afe0cc)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00afe0cc)); p = 0; n = 0; if (m) { p = (T_00afe0cc*)fn_00b2e4dc(m * sizeof(T_00afe0cc), 16); n = m; } } T_00afe0cc& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00afe0cc { char c[K]; };
struct Bf_00afe0cc { u32 n; char* p; Bf_00afe0cc() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00afe0cc(const char* s) : n(0) { p = dup(s, n); } ~Bf_00afe0cc() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct T_00afe0cc { int z[5]; Op_00afe0cc a, b; };
void f_00afe0cc(T_00afe0cc* t, Op_00afe0cc* x, Op_00afe0cc* y) { t->a = *x; t->b = *y; }
// as ._Z10f_00afe0ccP10T_00afe0ccP11Op_00afe0ccS2_ 00afe0cc
