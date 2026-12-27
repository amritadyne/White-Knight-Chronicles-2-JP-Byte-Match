extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C { stub_C(); virtual ~stub_C(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx;
struct Op { Rx* p; Op(Rx* q) : p(q) { if (p) fn_00b2df78(p); } Op() : p(0) {} Op(const Op& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op() { if (p) { fn_00b2decc(p); p = 0; } } Op& operator=(const Op& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of { void* p; s8 n; Of(const Of& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T> struct Ar { u8 cap; u8 n; T* d; Ar() : cap(0), n(0), d(0) {} ~Ar() { if (d) { for (s8 i = 0; i < n; i++) d[i].~T(); fn_00b2e380(d, cap * sizeof(T)); d = 0; cap = 0; n = 0; } } T& operator[](s8 i) { return d[i]; } };
template <class T> struct Pn { T* p; u8 n; Pn() : p(0), n(0) {} ~Pn() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; } void rs(s8 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; if (m) { p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } } T& operator[](u8 i) { return p[i]; } };
template <int K> struct Kt { char c[K]; };
struct Bf { u32 n; char* p; Bf() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; u8 m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf(const char* s) : n(0) { p = dup(s, n); } ~Bf() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
extern "C" { void fn_00b84d8c(void*, void**); void fn_00b78d88(void*, void*); void fn_00b7b0e8(void*, u8, void*); void fn_00b8313c(void*); }
struct Rx { int z[4]; void* q; };
struct G { int z[23]; char* w; };
static inline void gt(const Op& o, void** l) { *l = 0; if (o.p) fn_00b84d8c(o.p->q, l); }
static inline void* gu(const Op& o) { void* l = 0; if (o.p) fn_00b84d8c(o.p->q, &l); return l; }
static inline void* gv(Rx* p) { void* l = 0; if (p) fn_00b84d8c(p->q, &l); return l; }
struct T { s8 z; G* g; int y[2]; Op h[4]; };
struct G_tw : G {};
struct T_tw : T {};
void f(T* t, u32 k, const Op& o) { T_tw* t_q = (T_tw*)t; void* l = 0; G* g = t_q->g; G_tw* g_q = (G_tw*)g; if (o.p) fn_00b84d8c(o.p->q, &l); fn_00b7b0e8(g, k, l); fn_00b8313c(104 + g->w); t_q->h[k] = o; }
// as ._Z1fP1TjRK2Op 00b58788
