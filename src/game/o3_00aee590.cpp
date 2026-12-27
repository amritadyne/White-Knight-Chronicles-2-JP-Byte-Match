extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C_00aee590 { stub_C_00aee590(); virtual ~stub_C_00aee590(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00aee590;
struct Op_00aee590 { Rx_00aee590* p; Op_00aee590(Rx_00aee590* q) : p(q) { if (p) fn_00b2df78(p); } Op_00aee590() : p(0) {} Op_00aee590(const Op_00aee590& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00aee590() { if (p) { fn_00b2decc(p); p = 0; } } Op_00aee590& operator=(const Op_00aee590& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00aee590 { void* p; int n; Of_00aee590(const Of_00aee590& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00aee590() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00aee590> struct Ar_00aee590 { u32 cap; u32 n; T_00aee590* d; Ar_00aee590() : cap(0), n(0), d(0) {} ~Ar_00aee590() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00aee590(); fn_00b2e380(d, cap * sizeof(T_00aee590)); d = 0; cap = 0; n = 0; } } T_00aee590& operator[](int i) { return d[i]; } };
template <class T_00aee590> struct Pn_00aee590 { T_00aee590* p; u32 n; Pn_00aee590() : p(0), n(0) {} ~Pn_00aee590() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00aee590)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00aee590)); p = 0; n = 0; if (m) { p = (T_00aee590*)fn_00b2e4dc(m * sizeof(T_00aee590), 16); n = m; } } T_00aee590& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00aee590 { char c[K]; };
struct Bf_00aee590 { u32 n; char* p; Bf_00aee590() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00aee590(const char* s) : n(0) { p = dup(s, n); } ~Bf_00aee590() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct L_00aee590 { int z[5]; int a[7]; };
struct T_00aee590 { int z[12]; u32 i; int y[3]; L_00aee590* l; };
extern "C" void fn_00c60fb0(void*, const Op_00aee590&);
void f_00aee590(T_00aee590* t, Rx_00aee590* p) { int i = t->i; L_00aee590* l = t->l; fn_00c60fb0(l[i].a, Op_00aee590(p)); }
// as ._Z10f_00aee590P10T_00aee590P11Rx_00aee590 00aee590
