extern "C" void stub_any();
#include "wkc2.h"
extern "C" void fn_00bcc290(void*, void*);
inline void* operator new(unsigned int, void* p) throw() { return p; }
inline void operator delete(void* a, void* b) { fn_00bcc290(a, b); }
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C_00c6f218 { stub_C_00c6f218(); virtual ~stub_C_00c6f218(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00c6f218;
struct Op_00c6f218 { Rx_00c6f218* p; Op_00c6f218(Rx_00c6f218* q) : p(q) { if (p) fn_00b2df78(p); } Op_00c6f218() : p(0) {} Op_00c6f218(const Op_00c6f218& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00c6f218() { if (p) { fn_00b2decc(p); p = 0; } } Op_00c6f218& operator=(const Op_00c6f218& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00c6f218 { void* p; int n; Of_00c6f218(const Of_00c6f218& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00c6f218() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00c6f218> struct Ar_00c6f218 { u32 cap; u32 n; T_00c6f218* d; Ar_00c6f218() : cap(0), n(0), d(0) {} ~Ar_00c6f218() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00c6f218(); fn_00b2e380(d, cap * sizeof(T_00c6f218)); d = 0; cap = 0; n = 0; } } void rsv(u32 m) { if (cap > m) return; T_00c6f218* q = (T_00c6f218*)fn_00b2e4dc(m * sizeof(T_00c6f218), 16); fn_00bc8580(q, d, n * sizeof(T_00c6f218)); if (d) fn_00b2e380(d, cap * sizeof(T_00c6f218)); d = q; cap = m; } bool at(const T_00c6f218& x) { if (n >= cap) return false; new (&d[n]) T_00c6f218(x); n++; return true; } bool push(const T_00c6f218& x) { if (at(x)) return true; rsv(n + 4); return at(x); } void clr() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00c6f218(); fn_00b2e380(d, cap * sizeof(T_00c6f218)); n = 0; d = 0; cap = 0; } } Ar_00c6f218& operator=(const Ar_00c6f218& o); T_00c6f218& operator[](int i) { return d[i]; } };
template <class T_00c6f218> struct Pn_00c6f218 { T_00c6f218* p; u32 n; Pn_00c6f218() : p(0), n(0) {} ~Pn_00c6f218() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00c6f218)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00c6f218)); p = 0; n = 0; if (m) { p = (T_00c6f218*)fn_00b2e4dc(m * sizeof(T_00c6f218), 16); n = m; } } T_00c6f218& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00c6f218 { char c[K]; };
struct Bf_00c6f218 { u32 n; char* p; Bf_00c6f218() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00c6f218(const char* s) : n(0) { p = dup(s, n); } ~Bf_00c6f218() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct E_00c6f218 { int a, b, c; Op_00c6f218 p, q; };
void f_00c6f218(Ar_00c6f218<E_00c6f218>* a, const E_00c6f218& e) { a->push(e); }
// as ._Z10f_00c6f218P11Ar_00c6f218I10E_00c6f218ERKS0_ 00c6f218
