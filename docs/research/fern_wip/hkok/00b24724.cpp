extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C { stub_C(); virtual ~stub_C(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx;
struct Op { Rx* p; Op(Rx* q) : p(q) { if (p) fn_00b2df78(p); } Op() : p(0) {} Op(const Op& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op() { if (p) { fn_00b2decc(p); p = 0; } } Op& operator=(const Op& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of { void* p; int n; Of(const Of& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T> struct Ar { u32 cap; u32 n; T* d; Ar() : cap(0), n(0), d(0) {} ~Ar() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T(); fn_00b2e380(d, cap * sizeof(T)); d = 0; cap = 0; n = 0; } } T& operator[](int i) { return d[i]; } };
template <class T> struct Pn { T* p; u32 n; Pn() : p(0), n(0) {} ~Pn() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; if (m) { p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } } T& operator[](int i) { return p[i]; } };
template <int K> struct Kt { char c[K]; };
struct Bf { u32 n; char* p; static char* dp(const char* s, u32& m) { if (!s) return 0; int k = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(k, 8); if (!q) return 0; fn_00bc87a0(q, s); m = k; return q; } void set(char* q, u32 m) { rel(); p = q; n = m; } void rel() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); } void asg(const char* s) { if (s) as2(s, fn_00bc8710(s) + 1); } void as2(const char* s, u32 m) { char* q = (char*)fn_00b2e4dc(m, 8); if (q) { fn_00bc87a0(q, s); set(q, m); } } Bf() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf(const char* s) : n(0) { p = dup(s, n); } ~Bf() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct stub_S { char z[52]; Bf a, b; stub_S(void*); };
struct LL { u32 cap, n; int d; };
extern "C" { void fn_00c796f0(LL*, const stub_S&); int fn_00bc9020(void*); char* fn_00bca9a0(void*); float fn_00bcd260(void*); }
struct E { u8 b[12]; float v[8]; int y0[2]; Bf a, q; };
struct G { int z[5]; LL l; };
struct G2 { int z[6]; G** d; };
struct H { G2* g; int i, j; };
int f(char* s, int n, H** h) { H* p = *h; E* e = (E*)p->g->d[p->i]->l.d + p->j; char* s0 = fn_00bca9a0(s); if (s0) { u32 m = fn_00bc8710(s0) + 1; Bf* w = (Bf*)((u32)e + 60); char* q = (char*)fn_00b2e4dc(m, 8); if (q) { fn_00bc87a0(q, s0); w->set(q, m); } } e->v[4] = fn_00bcd260(s + 8); e->v[5] = fn_00bcd260(s + 16); if (n <= 3) { e->v[6] = e->v[2]; e->v[7] = e->v[3]; return 1; } e->v[6] = fn_00bcd260(s + 24); e->v[7] = fn_00bcd260(s + 32); if (n > 5) e->b[3] = fn_00bc9020(s + 40); return 1; }
// as ._Z1fPciPP1H 00b24724
