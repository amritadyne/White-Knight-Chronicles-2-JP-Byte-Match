extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32); int fn_00bc8710(const char*); void fn_00bc87a0(char*, const char*); }
struct stub_C_00b21d38 { stub_C_00b21d38(); virtual ~stub_C_00b21d38(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00b21d38;
struct Op_00b21d38 { Rx_00b21d38* p; Op_00b21d38(Rx_00b21d38* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b21d38() : p(0) {} Op_00b21d38(const Op_00b21d38& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b21d38() { if (p) { fn_00b2decc(p); p = 0; } } Op_00b21d38& operator=(const Op_00b21d38& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00b21d38 { void* p; int n; Of_00b21d38(const Of_00b21d38& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b21d38() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b21d38> struct Ar_00b21d38 { u32 cap; u32 n; T_00b21d38* d; Ar_00b21d38() : cap(0), n(0), d(0) {} ~Ar_00b21d38() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00b21d38(); fn_00b2e380(d, cap * sizeof(T_00b21d38)); d = 0; cap = 0; n = 0; } } T_00b21d38& operator[](int i) { return d[i]; } };
template <class T_00b21d38> struct Pn_00b21d38 { T_00b21d38* p; u32 n; Pn_00b21d38() : p(0), n(0) {} ~Pn_00b21d38() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00b21d38)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00b21d38)); p = 0; n = 0; if (m) { p = (T_00b21d38*)fn_00b2e4dc(m * sizeof(T_00b21d38), 16); n = m; } } T_00b21d38& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00b21d38 { char c[K]; };
struct Al_00b21d38 { u32 n; Al_00b21d38() : n(0) {} char* al(u32 m) { char* q = (char*)fn_00b2e4dc(m, 8); if (q) n = m; return q; } };
struct Bf_00b21d38 { Al_00b21d38 a; char* p; static char* dup(Al_00b21d38& a, const char* s) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = a.al(m); if (!q) return 0; fn_00bc87a0(q, s); return q; } Bf_00b21d38(const char* s) { p = dup(a, s); } ~Bf_00b21d38() { char* q = p; u32 m = a.n; if (q && m) fn_00b2e380(q, m); p = 0; a.n = 0; } };
struct T_00b21d38 { Bf_00b21d38 n; int a, b; Ar_00b21d38<Op_00b21d38> c; T_00b21d38(const char* s); };
T_00b21d38::T_00b21d38(const char* s) : n(s), a(0), b(0) {}
// as ._ZN10T_00b21d38C1EPKc 00b21d38
