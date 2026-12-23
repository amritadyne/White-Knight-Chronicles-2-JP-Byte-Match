extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C_00b25aa8 { stub_C_00b25aa8(); virtual ~stub_C_00b25aa8(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00b25aa8;
struct Op_00b25aa8 { Rx_00b25aa8* p; Op_00b25aa8(Rx_00b25aa8* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b25aa8() : p(0) {} Op_00b25aa8(const Op_00b25aa8& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b25aa8() { if (p) { fn_00b2decc(p); p = 0; } } Op_00b25aa8& operator=(const Op_00b25aa8& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00b25aa8 { void* p; int n; Of_00b25aa8(const Of_00b25aa8& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b25aa8() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b25aa8> struct Ar_00b25aa8 { u32 cap; u32 n; T_00b25aa8* d; Ar_00b25aa8() : cap(0), n(0), d(0) {} ~Ar_00b25aa8() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00b25aa8(); fn_00b2e380(d, cap * sizeof(T_00b25aa8)); d = 0; cap = 0; n = 0; } } T_00b25aa8& operator[](int i) { return d[i]; } };
template <class T_00b25aa8> struct Pn_00b25aa8 { T_00b25aa8* p; u32 n; Pn_00b25aa8() : p(0), n(0) {} ~Pn_00b25aa8() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00b25aa8)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00b25aa8)); p = 0; n = 0; if (m) { p = (T_00b25aa8*)fn_00b2e4dc(m * sizeof(T_00b25aa8), 16); n = m; } } T_00b25aa8& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00b25aa8 { char c[K]; };
struct Bf_00b25aa8 { u32 n; char* p; Bf_00b25aa8() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00b25aa8(const char* s) : n(0) { p = dup(s, n); } ~Bf_00b25aa8() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct S_00b25aa8 { char z[52]; Bf_00b25aa8 a, b;  };
extern "C" { static __attribute__((noinline)) S_00b25aa8 stub_fn_00b24eac(void* x) { __asm__ volatile ("" : : "r"(x) : "memory"); stub_any(); return *(S_00b25aa8*)x; } }
struct LL_00b25aa8 { u32 cap, n; void* d; };
extern "C" { void fn_00c796f0(LL_00b25aa8*, const S_00b25aa8&); int fn_00bc9020(void*); char* fn_00bca9a0(void*); float fn_00bcd260(void*); }
struct LL2_00b25aa8 : LL_00b25aa8 { u32 add(void* x) { fn_00c796f0(this, stub_fn_00b24eac(x)); return n - 1; } };
struct E_00b25aa8 { u8 b[12]; float v[8]; int y0[2]; Bf_00b25aa8 a; Bf_00b25aa8 q; };
struct G_00b25aa8 { int z[5]; LL2_00b25aa8 l; };
struct G2_00b25aa8 { int z[6]; G_00b25aa8** d; };
struct H_00b25aa8 { G2_00b25aa8* g; int i, j; };
int f_00b25aa8(void* s, void* x, H_00b25aa8** h) { H_00b25aa8* p = *h; G_00b25aa8* g = p->g->d[p->i]; p->j = g->l.add(x); E_00b25aa8* e = &((E_00b25aa8*)g->l.d)[p->j]; e->b[2] = fn_00bc9020(s); e->b[7] = 1; return 1; }
// as ._Z10f_00b25aa8PvS_PP10H_00b25aa8 00b25aa8
