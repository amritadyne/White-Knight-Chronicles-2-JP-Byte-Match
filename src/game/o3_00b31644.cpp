#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C_00b31644 { stub_C_00b31644(); virtual ~stub_C_00b31644(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00b31644;
struct Op_00b31644 { Rx_00b31644* p; Op_00b31644(Rx_00b31644* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b31644() : p(0) {} Op_00b31644(const Op_00b31644& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b31644() { if (p) { fn_00b2decc(p); p = 0; } } Op_00b31644& operator=(const Op_00b31644& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00b31644 { void* p; s8 n; Of_00b31644(const Of_00b31644& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b31644() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b31644> struct Ar_00b31644 { s8 cap; u8 n; T_00b31644* d; Ar_00b31644() : cap(0), n(0), d(0) {} ~Ar_00b31644() { if (d) { for (u8 i = 0; i < n; i++) d[i].~T_00b31644(); fn_00b2e380(d, cap * sizeof(T_00b31644)); d = 0; cap = 0; n = 0; } } T_00b31644& operator[](s8 i) { return d[i]; } };
template <class T_00b31644> struct Pn_00b31644 { T_00b31644* p; u32 n; Pn_00b31644() : p(0), n(0) {} ~Pn_00b31644() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00b31644)); p = 0; n = 0; } void rs(u8 m) { if (n == m) return; if (p) fn_00b2e380(p, n * sizeof(T_00b31644)); p = 0; if (m) { p = (T_00b31644*)fn_00b2e4dc(m * sizeof(T_00b31644), 16); n = m; } n = 0; } T_00b31644& operator[](s8 i) { return p[i]; } };
template <int K> struct Kt_00b31644 { char c[K]; };
struct Bf_00b31644 { u32 n; char* p; Bf_00b31644() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; s8 m = fn_00bc8710(s) + 1; n = m; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; fn_00bc87a0(q, s); return q; } Bf_00b31644(const char* s) : n(0) { p = dup(s, n); } ~Bf_00b31644() { char* q = p; int m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct Q8_00b31644 { int a, b; };
extern "C" { void fn_01059308(u32); void fn_01059408(u32); void fn_00bcdc40(u32) throw(); }
struct T_00b31644 { u32 h; Pn_00b31644<Q8_00b31644> a[2]; ~T_00b31644(); };
T_00b31644::~T_00b31644() { fn_01059308(h); fn_01059408(h); fn_00bcdc40(h); }
// as ._ZN10T_00b31644D1Ev 00b31644
