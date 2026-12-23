extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32); int fn_00bc8710(const char*); void fn_00bc87a0(char*, const char*); }
struct stub_C_00b07dd8 { stub_C_00b07dd8(); virtual ~stub_C_00b07dd8(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00b07dd8;
struct Op_00b07dd8 { Rx_00b07dd8* p; Op_00b07dd8(Rx_00b07dd8* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b07dd8() : p(0) {} Op_00b07dd8(const Op_00b07dd8& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b07dd8() { if (p) { fn_00b2decc(p); p = 0; } } Op_00b07dd8& operator=(const Op_00b07dd8& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00b07dd8 { void* p; int n; Of_00b07dd8(const Of_00b07dd8& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b07dd8() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b07dd8> struct Ar_00b07dd8 { u32 cap; u32 n; T_00b07dd8* d; Ar_00b07dd8() : cap(0), n(0), d(0) {} ~Ar_00b07dd8() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00b07dd8(); fn_00b2e380(d, cap * sizeof(T_00b07dd8)); d = 0; cap = 0; n = 0; } } T_00b07dd8& operator[](int i) { return d[i]; } };
template <class T_00b07dd8> struct Pn_00b07dd8 { T_00b07dd8* p; u32 n; Pn_00b07dd8() : p(0), n(0) {} ~Pn_00b07dd8() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00b07dd8)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00b07dd8)); p = 0; n = 0; if (m) { p = (T_00b07dd8*)fn_00b2e4dc(m * sizeof(T_00b07dd8), 16); n = m; } } T_00b07dd8& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00b07dd8 { char c[K]; };
struct Bf_00b07dd8 { u32 n; char* p; Bf_00b07dd8() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00b07dd8(const char* s) : n(0) { p = dup(s, n); } ~Bf_00b07dd8() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct L_00b07dd8 { int z[5]; int a; };
struct T_00b07dd8 { int z[52]; L_00b07dd8* l; };
extern "C" void fn_00c60fb0(void*, const Op_00b07dd8&);
void f_00b07dd8(T_00b07dd8* t, Rx_00b07dd8* p) { fn_00c60fb0(&t->l->a, Op_00b07dd8(p)); }
// as ._Z10f_00b07dd8P10T_00b07dd8P11Rx_00b07dd8 00b07dd8
