#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw() __attribute__((pure)); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C_00b0be08 { stub_C_00b0be08(); virtual ~stub_C_00b0be08(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00b0be08;
struct Op_00b0be08 { Rx_00b0be08* p; Op_00b0be08(Rx_00b0be08* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b0be08() : p(0) {} Op_00b0be08(const Op_00b0be08& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b0be08() { if (p) { fn_00b2decc(p); p = 0; } } Op_00b0be08& operator=(const Op_00b0be08& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00b0be08 { void* p; s8 n; Of_00b0be08(const Of_00b0be08& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b0be08() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b0be08> struct Ar_00b0be08 { int cap; s8 n; T_00b0be08* d; Ar_00b0be08() : cap(0), n(0), d(0) {} ~Ar_00b0be08() { if (d) { for (u8 i = 0; i < n; i++) d[i].~T_00b0be08(); fn_00b2e380(d, cap * sizeof(T_00b0be08)); d = 0; cap = 0; n = 0; } } T_00b0be08& operator[](s8 i) { return d[i]; } };
template <class T_00b0be08> struct Pn_00b0be08 { T_00b0be08* p; int n; Pn_00b0be08() : p(0), n(0) {} ~Pn_00b0be08() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00b0be08)); p = 0; n = 0; } void rs(u32 m) { if (n == m) return; if (p) fn_00b2e380(p, n * sizeof(T_00b0be08)); p = 0; n = 0; if (m) { p = (T_00b0be08*)fn_00b2e4dc(m * sizeof(T_00b0be08), 16); n = m; } } T_00b0be08& operator[](s8 i) { return p[i]; } };
template <int K> struct Kt_00b0be08 { char c[K]; };
struct Bf_00b0be08 { u32 n; char* p; Bf_00b0be08() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; s8 m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); n = m; if (!q) return 0; fn_00bc87a0(q, s); return q; } Bf_00b0be08(const char* s) : n(0) { p = dup(s, n); } ~Bf_00b0be08() { char* q = p; u8 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct T_00b0be08 { int z[4]; u16* a; int b, c; Pn_00b0be08<u16> d; };
static inline void g(Pn_00b0be08<u16>& d, const void* s, u32 n) { d.rs(n); fn_00bc8580(d.p, s, 2 * n); }
void f_00b0be08(T_00b0be08* t, int a, const void* s, int n, long long k) { if (k == 1) { t->a = (u16*)a; t->c = n; t->b = k; g(t->d, s, n); } }
// as ._Z10f_00b0be08P10T_00b0be08iPKvix 00b0be08
