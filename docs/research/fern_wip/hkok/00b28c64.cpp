extern "C" void stub_any();
#include "wkc2.h"
extern "C" void fn_00bcc290(void*, void*);
inline void* operator new(unsigned int, void* p) throw() { return p; }
inline void operator delete(void* a, void* b) { fn_00bcc290(a, b); }
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C { stub_C(); virtual ~stub_C(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx;
struct Op { Rx* p; Op(Rx* q) : p(q) { if (p) fn_00b2df78(p); } Op() : p(0) {} Op(const Op& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op() { if (p) { fn_00b2decc(p); p = 0; } } Op& operator=(const Op& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of { void* p; int n; Of(const Of& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T> struct Ar { u32 cap; u32 n; T* d; Ar() : cap(0), n(0), d(0) {} ~Ar() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T(); fn_00b2e380(d, cap * sizeof(T)); d = 0; cap = 0; n = 0; } } void rsv(u32 m) { if (cap > m) return; T* q = (T*)fn_00b2e4dc(m * sizeof(T), 16); fn_00bc8580(q, d, n * sizeof(T)); if (d) fn_00b2e380(d, cap * sizeof(T)); d = q; cap = m; } bool at(const T& x) { if (n >= cap) return false; new (&d[n]) T(x); n++; return true; } bool push(const T& x) { if (at(x)) return true; rsv(n + 4); return at(x); } void clr() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T(); fn_00b2e380(d, cap * sizeof(T)); n = 0; d = 0; cap = 0; } } Ar& operator=(const Ar& o); T& operator[](int i) { return d[i]; } };
template <class T> struct Pn { T* p; u32 n; Pn() : p(0), n(0) {} ~Pn() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; if (m) { p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } } T& operator[](int i) { return p[i]; } };
template <int K> struct Kt { char c[K]; };
struct Bf { u32 n; char* p; Bf() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf(const char* s) : n(0) { p = dup(s, n); } ~Bf() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
extern "C" { extern struct St { int c; int t; } gs; void fn_00b2a538(void*); void fn_00bc8190(void*); }
inline void operator delete(void* p) { fn_00bc8190(p); }
struct E48 { int z[2]; void* p; u32 n; int y[8]; ~E48() { void* q = p; u32 m = n; if (q) { gs.t -= m; gs.c--; fn_00b2e380(q, m); } } };
struct B40 { int z; Ar<E48> a; int y[6]; };
struct P { int z[2]; char m[768]; B40 b[128]; ~P() { fn_00b2a538(m); } };
struct T { P* p; };
void f(T* t) { delete t->p; }
// as ._Z1fP1T 00b28c64
