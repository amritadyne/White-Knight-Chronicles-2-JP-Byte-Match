#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C { stub_C(); virtual ~stub_C(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx;
struct Op { Rx* p; Op(Rx* q) : p(q) { if (p) fn_00b2df78(p); } Op() : p(0) {} Op(const Op& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op() { if (p) fn_00b2decc(p); } Op& operator=(const Op& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of { void* p; s8 n; Of(const Of& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T> struct Ar { s8 cap; s8 n; T* d; Ar() : cap(0), n(0), d(0) {} ~Ar() { if (d) { for (s8 i = 0; i < n; i++) d[i].~T(); fn_00b2e380(d, cap * sizeof(T)); d = 0; cap = 0; n = 0; } } T& operator[](u8 i) { return d[i]; } };
template <class T> struct Pn { T* p; s8 n; Pn() : p(0), n(0) {} ~Pn() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; } void rs(s8 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; if (m) { p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } } T& operator[](u8 i) { return p[i]; } };
template <int K> struct Kt { char c[K]; };
struct Bf { u32 n; char* p; Bf() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; u8 m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf(const char* s) : n(0) { p = dup(s, n); } ~Bf() { char* q = p; s8 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
extern "C" { extern void fn_00b6c434(void*, u32, u32); }
static inline u32 al4(u32 x) { return (15 + x) & ~15; }
struct St { u32 a, b, c, d; St() : a(0), b(0), c(0), d(0) {} u32 sz() { return al4(b * 4) + b * 48 + c * 32 + d * 16 + 16 * c; } };
struct T { int z[11]; void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } T(u32 n, u32 k) { fn_00b6c434(this, n, k); } };
extern "C" { int fn_00aea3a0(void*, St*); void fn_00af35d8(T*, void*, void*); void fn_00b6b9e4(T*); }
T* f(void* p) { St s; fn_00aea3a0(p, &s); s.c++; T* t = new T((s.sz()) & ~15, s.a); fn_00af35d8(t, p, 0); fn_00b6b9e4(t); return t; }
// as ._Z1fPv 00af37ec
