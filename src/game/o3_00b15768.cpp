extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32); int fn_00bc8710(const char*); void fn_00bc87a0(char*, const char*); }
struct stub_C_00b15768 { stub_C_00b15768(); virtual ~stub_C_00b15768(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00b15768;
struct Op_00b15768 { Rx_00b15768* p; Op_00b15768(Rx_00b15768* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b15768() : p(0) {} Op_00b15768(const Op_00b15768& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b15768() { if (p) { fn_00b2decc(p); p = 0; } } Op_00b15768& operator=(const Op_00b15768& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00b15768 { void* p; int n; Of_00b15768(const Of_00b15768& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b15768() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b15768> struct Ar_00b15768 { u32 cap; u32 n; T_00b15768* d; Ar_00b15768() : cap(0), n(0), d(0) {} ~Ar_00b15768() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00b15768(); fn_00b2e380(d, cap * sizeof(T_00b15768)); d = 0; cap = 0; n = 0; } } T_00b15768& operator[](int i) { return d[i]; } };
template <class T_00b15768> struct Pn_00b15768 { T_00b15768* p; u32 n; Pn_00b15768() : p(0), n(0) {} ~Pn_00b15768() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00b15768)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00b15768)); p = 0; n = 0; if (m) { p = (T_00b15768*)fn_00b2e4dc(m * sizeof(T_00b15768), 16); n = m; } } T_00b15768& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00b15768 { char c[K]; };
struct Bf_00b15768 { u32 n; char* p; Bf_00b15768() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00b15768(const char* s) : n(0) { p = dup(s, n); } ~Bf_00b15768() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
extern "C" void fn_00b2446c(void*, void*, void*);
struct stub_D_00b15768 : stub_C_00b15768 { int z; };
struct L1_00b15768 : stub_D_00b15768, Bf_00b15768 { virtual ~L1_00b15768() {} };
struct T_00b15768 : L1_00b15768 { Ar_00b15768<Op_00b15768> a; T_00b15768() {} virtual ~T_00b15768(); };
T_00b15768* f_00b15768(void*, void* x, void* y) { T_00b15768* t = new T_00b15768; fn_00b2446c(t, x, y); return t; }
// as ._Z10f_00b15768PvS_S_ 00b15768
