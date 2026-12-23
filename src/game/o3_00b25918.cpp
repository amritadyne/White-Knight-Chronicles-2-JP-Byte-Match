extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C_00b25918 { stub_C_00b25918(); virtual ~stub_C_00b25918(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00b25918;
struct Op_00b25918 { Rx_00b25918* p; Op_00b25918(Rx_00b25918* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b25918() : p(0) {} Op_00b25918(const Op_00b25918& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b25918() { if (p) { fn_00b2decc(p); p = 0; } } Op_00b25918& operator=(const Op_00b25918& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00b25918 { void* p; int n; Of_00b25918(const Of_00b25918& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b25918() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b25918> struct Ar_00b25918 { u32 cap; u32 n; T_00b25918* d; Ar_00b25918() : cap(0), n(0), d(0) {} ~Ar_00b25918() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00b25918(); fn_00b2e380(d, cap * sizeof(T_00b25918)); d = 0; cap = 0; n = 0; } } T_00b25918& operator[](int i) { return d[i]; } };
template <class T_00b25918> struct Pn_00b25918 { T_00b25918* p; u32 n; Pn_00b25918() : p(0), n(0) {} ~Pn_00b25918() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00b25918)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00b25918)); p = 0; n = 0; if (m) { p = (T_00b25918*)fn_00b2e4dc(m * sizeof(T_00b25918), 16); n = m; } } T_00b25918& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00b25918 { char c[K]; };
struct Bf_00b25918 { u32 n; char* p; Bf_00b25918() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00b25918(const char* s) : n(0) { p = dup(s, n); } ~Bf_00b25918() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct S_00b25918 { char z[52]; Bf_00b25918 a, b;  };
extern "C" { static __attribute__((noinline)) S_00b25918 fn_00b24eac(void* x) { __asm__ volatile ("" : : "r"(x) : "memory"); stub_any(); return *(S_00b25918*)x; } }
struct LL_00b25918 { u32 cap, n; int d; };
extern "C" { void fn_00c796f0(LL_00b25918*, const S_00b25918&); int fn_00bc9020(void*); char* fn_00bca9a0(void*); float fn_00bcd260(void*); }
struct T_00b25918 { int z[5]; LL_00b25918 l; };
u32 f_00b25918(T_00b25918* t, void* x) { LL_00b25918& l = t->l; fn_00c796f0(&l, fn_00b24eac(x)); return l.n - 1; }
// as ._Z10f_00b25918P10T_00b25918Pv 00b25918
