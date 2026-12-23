extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C_00aefa9c { stub_C_00aefa9c(); virtual ~stub_C_00aefa9c(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00aefa9c;
struct Op_00aefa9c { Rx_00aefa9c* p; Op_00aefa9c(Rx_00aefa9c* q) : p(q) { if (p) fn_00b2df78(p); } Op_00aefa9c() : p(0) {} Op_00aefa9c(const Op_00aefa9c& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00aefa9c() { if (p) { fn_00b2decc(p); p = 0; } } Op_00aefa9c& operator=(const Op_00aefa9c& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00aefa9c { void* p; int n; Of_00aefa9c(const Of_00aefa9c& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00aefa9c() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00aefa9c> struct Ar_00aefa9c { u32 cap; u32 n; T_00aefa9c* d; Ar_00aefa9c() : cap(0), n(0), d(0) {} ~Ar_00aefa9c() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00aefa9c(); fn_00b2e380(d, cap * sizeof(T_00aefa9c)); d = 0; cap = 0; n = 0; } } T_00aefa9c& operator[](int i) { return d[i]; } };
template <class T_00aefa9c> struct Pn_00aefa9c { T_00aefa9c* p; u32 n; Pn_00aefa9c() : p(0), n(0) {} ~Pn_00aefa9c() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00aefa9c)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00aefa9c)); p = 0; n = 0; if (m) { p = (T_00aefa9c*)fn_00b2e4dc(m * sizeof(T_00aefa9c), 16); n = m; } } T_00aefa9c& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00aefa9c { char c[K]; };
struct Bf_00aefa9c { u32 n; char* p; Bf_00aefa9c() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00aefa9c(const char* s) : n(0) { p = dup(s, n); } ~Bf_00aefa9c() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
extern "C" { static __attribute__((noinline)) void fn_00aecf9c(void* a, void* b) { __asm__ volatile ("" : : "r"(a), "r"(b) : "memory"); stub_any(); } }
extern "C" { static __attribute__((noinline)) void fn_00aef75c(void* a) { __asm__ volatile ("" : : "r"(a) : "memory"); stub_any(); } }
extern "C" {  void fn_00aec3b8(void*, void*); }
struct A_00aefa9c { char z[52]; void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } A_00aefa9c() { fn_00aef75c(this); } };
struct T_00aefa9c : stub_C_00aefa9c { int z; Ar_00aefa9c<Op_00aefa9c> a; bool b; T_00aefa9c() : b(false) {} virtual ~T_00aefa9c(); };
T_00aefa9c* f_00aefa9c(void*, void* x) { A_00aefa9c* a = new A_00aefa9c; fn_00aec3b8(a, x); T_00aefa9c* t = new T_00aefa9c; fn_00aecf9c(t, a); return t; }
// as ._Z10f_00aefa9cPvS_ 00aefa9c
