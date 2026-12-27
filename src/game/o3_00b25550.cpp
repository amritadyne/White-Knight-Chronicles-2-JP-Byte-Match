extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C_00b25550 { stub_C_00b25550(); virtual ~stub_C_00b25550(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00b25550;
struct Op_00b25550 { Rx_00b25550* p; Op_00b25550(Rx_00b25550* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b25550() : p(0) {} Op_00b25550(const Op_00b25550& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b25550() { if (p) { fn_00b2decc(p); p = 0; } } Op_00b25550& operator=(const Op_00b25550& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00b25550 { void* p; int n; Of_00b25550(const Of_00b25550& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b25550() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b25550> struct Ar_00b25550 { u32 cap; u32 n; T_00b25550* d; Ar_00b25550() : cap(0), n(0), d(0) {} ~Ar_00b25550() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00b25550(); fn_00b2e380(d, cap * sizeof(T_00b25550)); d = 0; cap = 0; n = 0; } } T_00b25550& operator[](int i) { return d[i]; } };
template <class T_00b25550> struct Pn_00b25550 { T_00b25550* p; u32 n; Pn_00b25550() : p(0), n(0) {} ~Pn_00b25550() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00b25550)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00b25550)); p = 0; n = 0; if (m) { p = (T_00b25550*)fn_00b2e4dc(m * sizeof(T_00b25550), 16); n = m; } } T_00b25550& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00b25550 { char c[K]; };
struct Bf_00b25550 { u32 n; char* p; static char* dp(const char* s, u32& m) { if (!s) return 0; int k = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(k, 8); if (!q) return 0; fn_00bc87a0(q, s); m = k; return q; } void set(char* q, u32 m) { rel(); p = q; n = m; } void rel() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); } void asg(const char* s) { if (s) as2(s, fn_00bc8710(s) + 1); } void as2(const char* s, u32 m) { char* q = (char*)fn_00b2e4dc(m, 8); if (q) { fn_00bc87a0(q, s); set(q, m); } } Bf_00b25550() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00b25550(const char* s) : n(0) { p = dup(s, n); } ~Bf_00b25550() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct stub_S_00b25550 { char z[52]; Bf_00b25550 a, b; stub_S_00b25550(void*); };
struct LL_00b25550 { u32 cap, n; int d; };
extern "C" { void fn_00c796f0(LL_00b25550*, const stub_S_00b25550&); int fn_00bc9020(void*); char* fn_00bca9a0(void*); float fn_00bcd260(void*); }
struct E_00b25550 { u8 b[12]; float v[8]; int y0[2]; Bf_00b25550 a, q; };
struct G_00b25550 { int z[5]; LL_00b25550 l; };
struct G2_00b25550 { int z[6]; G_00b25550** d; };
struct H_00b25550 { G2_00b25550* g; int i, j; };
int f_00b25550(char* s, int, H_00b25550** h) { H_00b25550* p = *h; E_00b25550* e = (E_00b25550*)p->g->d[p->i]->l.d + p->j; char* s0 = fn_00bca9a0(s); if (s0) { u32 m = fn_00bc8710(s0) + 1; Bf_00b25550* w = (Bf_00b25550*)((u32)e + 52); char* q = (char*)fn_00b2e4dc(m, 8); if (q) { fn_00bc87a0(q, s0); w->set(q, m); } } e->v[0] = fn_00bcd260(s + 8); e->v[1] = fn_00bcd260(s + 16); e->v[2] = fn_00bcd260(s + 24); e->v[3] = fn_00bcd260(s + 32); return 1; }
// as ._Z10f_00b25550PciPP10H_00b25550 00b25550
