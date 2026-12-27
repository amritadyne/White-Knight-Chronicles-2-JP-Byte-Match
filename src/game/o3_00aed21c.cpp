extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32); int fn_00bc8710(const char*); void fn_00bc87a0(char*, const char*); }
struct stub_C_00aed21c { stub_C_00aed21c(); virtual ~stub_C_00aed21c(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00aed21c;
struct Op_00aed21c { Rx_00aed21c* p; Op_00aed21c(Rx_00aed21c* q) : p(q) { if (p) fn_00b2df78(p); } Op_00aed21c() : p(0) {} Op_00aed21c(const Op_00aed21c& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00aed21c() { if (p) { fn_00b2decc(p); p = 0; } } Op_00aed21c& operator=(const Op_00aed21c& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00aed21c { void* p; int n; Of_00aed21c(const Of_00aed21c& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00aed21c() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00aed21c> struct Ar_00aed21c { u32 cap; u32 n; T_00aed21c* d; Ar_00aed21c() : cap(0), n(0), d(0) {} ~Ar_00aed21c() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00aed21c(); fn_00b2e380(d, cap * sizeof(T_00aed21c)); d = 0; cap = 0; n = 0; } } T_00aed21c& operator[](int i) { return d[i]; } };
template <class T_00aed21c> struct Pn_00aed21c { T_00aed21c* p; u32 n; Pn_00aed21c() : p(0), n(0) {} ~Pn_00aed21c() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00aed21c)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00aed21c)); p = 0; n = 0; if (m) { p = (T_00aed21c*)fn_00b2e4dc(m * sizeof(T_00aed21c), 16); n = m; } } T_00aed21c& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00aed21c { char c[K]; };
struct Bf_00aed21c { u32 n; char* p; Bf_00aed21c() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00aed21c(const char* s) : n(0) { p = dup(s, n); } ~Bf_00aed21c() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct T_00aed21c : stub_C_00aed21c { int z; Ar_00aed21c<Op_00aed21c> a; bool b; T_00aed21c() : b(false) {} virtual ~T_00aed21c(); };
T_00aed21c* f_00aed21c() { return new T_00aed21c; }
// as ._Z10f_00aed21cv 00aed21c
