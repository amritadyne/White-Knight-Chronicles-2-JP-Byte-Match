extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C_00b2446c { stub_C_00b2446c(); virtual ~stub_C_00b2446c(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00b2446c;
struct Op_00b2446c { Rx_00b2446c* p; Op_00b2446c(Rx_00b2446c* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b2446c() : p(0) {} Op_00b2446c(const Op_00b2446c& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b2446c() { if (p) { fn_00b2decc(p); p = 0; } } Op_00b2446c& operator=(const Op_00b2446c& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00b2446c { void* p; int n; Of_00b2446c(const Of_00b2446c& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b2446c() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b2446c> struct Ar_00b2446c { u32 cap; u32 n; T_00b2446c* d; Ar_00b2446c() : cap(0), n(0), d(0) {} ~Ar_00b2446c() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00b2446c(); fn_00b2e380(d, cap * sizeof(T_00b2446c)); d = 0; cap = 0; n = 0; } } T_00b2446c& operator[](int i) { return d[i]; } };
template <class T_00b2446c> struct Pn_00b2446c { T_00b2446c* p; u32 n; Pn_00b2446c() : p(0), n(0) {} ~Pn_00b2446c() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00b2446c)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00b2446c)); p = 0; n = 0; if (m) { p = (T_00b2446c*)fn_00b2e4dc(m * sizeof(T_00b2446c), 16); n = m; } } T_00b2446c& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00b2446c { char c[K]; };
struct Bf_00b2446c { u32 n; char* p; Bf_00b2446c() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00b2446c(const char* s) : n(0) { p = dup(s, n); } ~Bf_00b2446c() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
extern "C" { void* fn_00bc8b30(u32); void fn_00bc8190(void*); }
struct stub_X_00b2446c { char z[3784]; stub_X_00b2446c(); ~stub_X_00b2446c(); void* operator new(unsigned int n) { return fn_00bc8b30(n); } void operator delete(void* p) { fn_00bc8190(p); } };
extern "C" { void fn_00bcaa70(stub_X_00b2446c*); void fn_00bcaaa0(stub_X_00b2446c*); void fn_00bcaa90(stub_X_00b2446c*, char*, long); void fn_00bcdf20(stub_X_00b2446c*, void*, void*); void sV(); }
struct B_00b2446c { u32 n; char* p; B_00b2446c(u32 m) : n(m), p(0) { if (m) p = (char*)fn_00b2e4dc(m, 16); } ~B_00b2446c() { if (p) fn_00b2e380(p, n); } };
struct C_00b2446c { void* t; int a, b; C_00b2446c(void* q) : t(q), a(-1), b(-1) {} };
void f_00b2446c(void* t, const char* s, int n) { B_00b2446c b(n + 1); fn_00bc8580(b.p, s, n); b.p[n] = 0; stub_X_00b2446c* x = new stub_X_00b2446c; C_00b2446c c(t); fn_00bcaa90(x, b.p, n); fn_00bcdf20(x, (void*)sV, &c); x->~stub_X_00b2446c(); fn_00bc8190(x); }
// as ._Z10f_00b2446cPvPKci 00b2446c
