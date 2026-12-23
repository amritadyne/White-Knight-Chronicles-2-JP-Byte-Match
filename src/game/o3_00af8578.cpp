extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C_00af8578 { stub_C_00af8578(); virtual ~stub_C_00af8578(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00af8578;
struct Op_00af8578 { Rx_00af8578* p; Op_00af8578(Rx_00af8578* q) : p(q) { if (p) fn_00b2df78(p); } Op_00af8578() : p(0) {} Op_00af8578(const Op_00af8578& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00af8578() { if (p) { fn_00b2decc(p); p = 0; } } Op_00af8578& operator=(const Op_00af8578& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00af8578 { void* p; int n; Of_00af8578(const Of_00af8578& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00af8578() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00af8578> struct Ar_00af8578 { u32 cap; u32 n; T_00af8578* d; Ar_00af8578() : cap(0), n(0), d(0) {} ~Ar_00af8578() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00af8578(); fn_00b2e380(d, cap * sizeof(T_00af8578)); d = 0; cap = 0; n = 0; } } T_00af8578& operator[](int i) { return d[i]; } };
template <class T_00af8578> struct Pn_00af8578 { T_00af8578* p; u32 n; Pn_00af8578() : p(0), n(0) {} ~Pn_00af8578() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00af8578)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00af8578)); p = 0; n = 0; if (m) { p = (T_00af8578*)fn_00b2e4dc(m * sizeof(T_00af8578), 16); n = m; } } T_00af8578& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00af8578 { char c[K]; };
struct Bf_00af8578 { u32 n; char* p; Bf_00af8578() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00af8578(const char* s) : n(0) { p = dup(s, n); } ~Bf_00af8578() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
extern "C" { void fn_00c61ff4(void*, const Op_00af8578&); void fn_00b497b8(void*, void*, void*, void*); }
struct E_00af8578 { char c[48]; };
struct H_00af8578 { char c[72]; E_00af8578 e[1]; };
struct T_00af8578 { int z[47]; int q[9]; H_00af8578* h; int n; };
void f_00af8578(T_00af8578* t, void* a, void* b, Rx_00af8578* p) { fn_00c61ff4(t->q, Op_00af8578(p)); fn_00b497b8(a, b, p, &t->h->e[t->n++]); }
// as ._Z10f_00af8578P10T_00af8578PvS1_P11Rx_00af8578 00af8578
