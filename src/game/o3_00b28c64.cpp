extern "C" void stub_any();
#include "wkc2.h"
extern "C" void fn_00bcc290(void*, void*);
inline void* operator new(unsigned int, void* p) throw() { return p; }
inline void operator delete(void* a, void* b) { fn_00bcc290(a, b); }
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C_00b28c64 { stub_C_00b28c64(); virtual ~stub_C_00b28c64(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00b28c64;
struct Op_00b28c64 { Rx_00b28c64* p; Op_00b28c64(Rx_00b28c64* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b28c64() : p(0) {} Op_00b28c64(const Op_00b28c64& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b28c64() { if (p) { fn_00b2decc(p); p = 0; } } Op_00b28c64& operator=(const Op_00b28c64& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00b28c64 { void* p; int n; Of_00b28c64(const Of_00b28c64& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b28c64() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b28c64> struct Ar_00b28c64 { u32 cap; u32 n; T_00b28c64* d; Ar_00b28c64() : cap(0), n(0), d(0) {} ~Ar_00b28c64() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00b28c64(); fn_00b2e380(d, cap * sizeof(T_00b28c64)); d = 0; cap = 0; n = 0; } } void rsv(u32 m) { if (cap > m) return; T_00b28c64* q = (T_00b28c64*)fn_00b2e4dc(m * sizeof(T_00b28c64), 16); fn_00bc8580(q, d, n * sizeof(T_00b28c64)); if (d) fn_00b2e380(d, cap * sizeof(T_00b28c64)); d = q; cap = m; } bool at(const T_00b28c64& x) { if (n >= cap) return false; new (&d[n]) T_00b28c64(x); n++; return true; } bool push(const T_00b28c64& x) { if (at(x)) return true; rsv(n + 4); return at(x); } void clr() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00b28c64(); fn_00b2e380(d, cap * sizeof(T_00b28c64)); n = 0; d = 0; cap = 0; } } Ar_00b28c64& operator=(const Ar_00b28c64& o); T_00b28c64& operator[](int i) { return d[i]; } };
template <class T_00b28c64> struct Pn_00b28c64 { T_00b28c64* p; u32 n; Pn_00b28c64() : p(0), n(0) {} ~Pn_00b28c64() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00b28c64)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00b28c64)); p = 0; n = 0; if (m) { p = (T_00b28c64*)fn_00b2e4dc(m * sizeof(T_00b28c64), 16); n = m; } } T_00b28c64& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00b28c64 { char c[K]; };
struct Bf_00b28c64 { u32 n; char* p; Bf_00b28c64() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00b28c64(const char* s) : n(0) { p = dup(s, n); } ~Bf_00b28c64() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
extern "C" { extern struct St_00b28c64 { int c; int t; } gs; void fn_00b2a538(void*); void fn_00bc8190(void*); }
inline void operator delete(void* p) { fn_00bc8190(p); }
struct E48_00b28c64 { int z[2]; void* p; u32 n; int y[8]; ~E48_00b28c64() { void* q = p; u32 m = n; if (q) { gs.t -= m; gs.c--; fn_00b2e380(q, m); } } };
struct B40_00b28c64 { int z; Ar_00b28c64<E48_00b28c64> a; int y[6]; };
struct P_00b28c64 { int z[2]; char m[768]; B40_00b28c64 b[128]; ~P_00b28c64() { fn_00b2a538(m); } };
struct T_00b28c64 { P_00b28c64* p; };
void f_00b28c64(T_00b28c64* t) { delete t->p; }
// as ._Z10f_00b28c64P10T_00b28c64 00b28c64
