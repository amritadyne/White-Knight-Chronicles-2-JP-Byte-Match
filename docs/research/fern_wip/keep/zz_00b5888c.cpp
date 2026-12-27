// the function starts at 12 mod 16 in the original file
__asm__(".text\n\tnop\n\tnop\n\tnop\n");
extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32); int fn_00bc8710(const char*); void fn_00bc87a0(char*, const char*); }
struct stub_C { stub_C(); virtual ~stub_C(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx;
struct Op { Rx* p; Op(Rx* q) : p(q) { if (p) fn_00b2df78(p); } Op() : p(0) {} Op(const Op& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op() { if (p) { fn_00b2decc(p); p = 0; } } Op& operator=(const Op& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of { void* p; int n; Of(const Of& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T> struct Ar { u32 cap; u32 n; T* d; Ar() : cap(0), n(0), d(0) {} ~Ar() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T(); fn_00b2e380(d, cap * sizeof(T)); d = 0; cap = 0; n = 0; } } T& operator[](int i) { return d[i]; } };
template <class T> struct Pn { T* p; u32 n; Pn() : p(0), n(0) {} ~Pn() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; if (m) { p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } } T& operator[](int i) { return p[i]; } };
template <int K> struct Kt { char c[K]; };
struct Bf { u32 n; char* p; Bf() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf(const char* s) : n(0) { p = dup(s, n); } ~Bf() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct Pq { u32 a, b; Pq() : a(0), b(0) {} };
struct Q; extern "C" { void fn_00b78e2c(Q*, u32*); void fn_00b78e38(Q*, u32*); }
struct Pr { u32 a, b; void cl() volatile { a = 0; b = 0; } };
struct Bb : stub_C { u32 rc; Pq b; virtual ~Bb(); }; struct D : Bb { u32 v; D() { cl(); } void cl() volatile { v = 0; } void sv(u32 x) volatile { v = x; } virtual ~D(); };
struct T { int z; Q* q; Op x, y, x2; int w[3]; Op y2; u32 k; char g[960]; u32 e; };
void f(volatile T* t_c) { T* t = (T*)t_c; u32 a, b; Q* q = t->q; fn_00b78e2c(q, &a); fn_00b78e38(q, &b); D* p = new D; D* r = new D; p->v = a; r->v = b; t->x = Op((Rx*)(void*)p); t->y = Op((Rx*)(void*)r); t->x2 = t->x; t->y2 = t->y; t->k = 0; t->e = 0; }
// as ._Z1fPV1T 00b5888c
