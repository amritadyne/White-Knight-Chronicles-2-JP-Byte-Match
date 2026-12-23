extern "C" void stub_any();
#include "wkc2.h"
extern "C" void fn_00bcc290(void*, void*);
inline void* operator new(unsigned int, void* p) throw() { return p; }
inline void operator delete(void* a, void* b) { fn_00bcc290(a, b); }
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C_00b20fdc { stub_C_00b20fdc(); virtual ~stub_C_00b20fdc(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00b20fdc;
struct Op_00b20fdc { Rx_00b20fdc* p; Op_00b20fdc(Rx_00b20fdc* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b20fdc() : p(0) {} Op_00b20fdc(const Op_00b20fdc& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b20fdc() { if (p) { fn_00b2decc(p); p = 0; } } Op_00b20fdc& operator=(const Op_00b20fdc& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00b20fdc { void* p; int n; Of_00b20fdc(const Of_00b20fdc& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b20fdc() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b20fdc> struct Ar_00b20fdc { u32 cap; u32 n; T_00b20fdc* d; Ar_00b20fdc() : cap(0), n(0), d(0) {} ~Ar_00b20fdc() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00b20fdc(); fn_00b2e380(d, cap * sizeof(T_00b20fdc)); d = 0; cap = 0; n = 0; } } void rsv(u32 m) { if (cap > m) return; T_00b20fdc* q = (T_00b20fdc*)fn_00b2e4dc(m * sizeof(T_00b20fdc), 16); fn_00bc8580(q, d, n * sizeof(T_00b20fdc)); if (d) fn_00b2e380(d, cap * sizeof(T_00b20fdc)); d = q; cap = m; } bool at(const T_00b20fdc& x) { if (n >= cap) return false; new (&d[n]) T_00b20fdc(x); n++; return true; } bool push(const T_00b20fdc& x) { if (at(x)) return true; rsv(n + 4); return at(x); } void clr() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00b20fdc(); fn_00b2e380(d, cap * sizeof(T_00b20fdc)); n = 0; d = 0; cap = 0; } } Ar_00b20fdc& operator=(const Ar_00b20fdc& o); T_00b20fdc& operator[](int i) { return d[i]; } };
template <class T_00b20fdc> struct Pn_00b20fdc { T_00b20fdc* p; u32 n; Pn_00b20fdc() : p(0), n(0) {} ~Pn_00b20fdc() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00b20fdc)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00b20fdc)); p = 0; n = 0; if (m) { p = (T_00b20fdc*)fn_00b2e4dc(m * sizeof(T_00b20fdc), 16); n = m; } } T_00b20fdc& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00b20fdc { char c[K]; };
struct Bf_00b20fdc { u32 n; char* p; Bf_00b20fdc() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00b20fdc(const char* s) : n(0) { p = dup(s, n); } ~Bf_00b20fdc() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct E_00b20fdc { int a, b; E_00b20fdc(int x, int y) : a(x), b(y) {} E_00b20fdc(const E_00b20fdc& o) { int* p = (int*)this; p[1] = o.b; p[0] = o.a; } };
struct Q_00b20fdc { int z[4]; Ar_00b20fdc<E_00b20fdc> a; };
struct G_00b20fdc { int z[4]; Q_00b20fdc* e; };
struct T_00b20fdc { int z[6]; G_00b20fdc* g; };
void f_00b20fdc(T_00b20fdc* t, int i, int j, int a, int b) { t->g[i].e[j].a.push(E_00b20fdc(a, b)); }
// as ._Z10f_00b20fdcP10T_00b20fdciiii 00b20fdc
