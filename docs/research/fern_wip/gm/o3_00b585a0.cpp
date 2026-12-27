#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C { stub_C(); virtual ~stub_C(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx;
struct Op { Rx* p; Op(Rx* q) : p(q) { if (p) fn_00b2df78(p); } Op() : p(0) {} Op(const Op& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op() { if (p) { fn_00b2decc(p); p = 0; } } Op& operator=(const Op& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of { void* p; int n; Of(const Of& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T> struct Ar { u32 cap; u32 n; T* d; Ar() : cap(0), n(0), d(0) {} ~Ar() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T(); fn_00b2e380(d, cap * sizeof(T)); d = 0; cap = 0; n = 0; } } T& operator[](int i) { return d[i]; } };
template <class T> struct Pn { T* p; u32 n; Pn() : p(0), n(0) {} ~Pn() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; if (m) { p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } } T& operator[](int i) { return p[i]; } };
template <int K> struct Kt { char c[K]; };
struct Bf { u32 n; char* p; Bf() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf(const char* s) : n(0) { p = dup(s, n); } ~Bf() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
extern "C" { struct D { u8 a; char z[7]; u16 c, d; char y[2]; u8 e; u32 f, g; }; D* fn_00b63400(void*); u8 fn_00b7798c(int); struct Sm; void fn_00b7b0e8(void*, u8, Sm*); void fn_00b78d88(void*, Sm*); int fn_00b8313c(void*); }
struct SB {  virtual ~SB() {} };
struct Sm : SB { u8 z, k; u32 a, b; u16 c, d; u8 e, g; Sm(u8 kk, u8 gg, D* d) { k = kk; g = gg; b = d->f; c = d->c; this->d = d->d; a = d->g; e = d->e; z = 0; } virtual ~Sm() {} };
struct Q { int z[23]; char* p; };
struct T { int z; Q* q; int y[2]; Op h[4]; Op k; };
static inline void sw(Q* q, int i, void* p) { if (p) { D* d = fn_00b63400(p); Sm s(fn_00b7798c(d->a & 159), (d->a & 32) ? 1 : 2, d); fn_00b7b0e8(q, i, &s); } else fn_00b7b0e8(q, i, 0); }
void f(const T* t_c, u8 i, void* p) { T* t = (T*)t_c; Q* q = t->q; sw(q, i, p); fn_00b8313c(q->p + 104); t->h[i] = Op(0); }
// as ._Z1fPK1ThPv 00b585a0
