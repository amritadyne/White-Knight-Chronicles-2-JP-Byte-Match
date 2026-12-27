extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32); int fn_00bc8710(const char*); void fn_00bc87a0(char*, const char*); }
struct stub_C_00af8d9c { stub_C_00af8d9c(); virtual ~stub_C_00af8d9c(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00af8d9c;
struct Op_00af8d9c { Rx_00af8d9c* p; Op_00af8d9c(Rx_00af8d9c* q) : p(q) { if (p) fn_00b2df78(p); } Op_00af8d9c() : p(0) {} Op_00af8d9c(const Op_00af8d9c& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00af8d9c() { if (p) { fn_00b2decc(p); p = 0; } } Op_00af8d9c& operator=(const Op_00af8d9c& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00af8d9c { void* p; int n; Of_00af8d9c(const Of_00af8d9c& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00af8d9c() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00af8d9c> struct Ar_00af8d9c { u32 cap; u32 n; T_00af8d9c* d; Ar_00af8d9c() : cap(0), n(0), d(0) {} ~Ar_00af8d9c() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00af8d9c(); fn_00b2e380(d, cap * sizeof(T_00af8d9c)); d = 0; cap = 0; n = 0; } } T_00af8d9c& operator[](int i) { return d[i]; } };
template <class T_00af8d9c> struct Pn_00af8d9c { T_00af8d9c* p; u32 n; Pn_00af8d9c() : p(0), n(0) {} ~Pn_00af8d9c() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00af8d9c)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00af8d9c)); p = 0; n = 0; if (m) { p = (T_00af8d9c*)fn_00b2e4dc(m * sizeof(T_00af8d9c), 16); n = m; } } T_00af8d9c& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00af8d9c { char c[K]; };
struct Bf_00af8d9c { u32 n; char* p; Bf_00af8d9c() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00af8d9c(const char* s) : n(0) { p = dup(s, n); } ~Bf_00af8d9c() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct E_00af8d9c { int a; Op_00af8d9c p; };
struct T_00af8d9c { int z[17]; E_00af8d9c e[8]; };
void f_00af8d9c(T_00af8d9c* t, int i, const E_00af8d9c& e) { t->e[i] = e; }
// as ._Z10f_00af8d9cP10T_00af8d9ciRK10E_00af8d9c 00af8d9c
