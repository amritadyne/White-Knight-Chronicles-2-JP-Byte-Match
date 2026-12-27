extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C_00af8410 { stub_C_00af8410(); virtual ~stub_C_00af8410(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00af8410;
struct Op_00af8410 { Rx_00af8410* p; Op_00af8410(Rx_00af8410* q) : p(q) { if (p) fn_00b2df78(p); } Op_00af8410() : p(0) {} Op_00af8410(const Op_00af8410& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00af8410() { if (p) { fn_00b2decc(p); p = 0; } } Op_00af8410& operator=(const Op_00af8410& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00af8410 { void* p; int n; Of_00af8410(const Of_00af8410& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00af8410() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00af8410> struct Ar_00af8410 { u32 cap; u32 n; T_00af8410* d; Ar_00af8410() : cap(0), n(0), d(0) {} ~Ar_00af8410() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00af8410(); fn_00b2e380(d, cap * sizeof(T_00af8410)); d = 0; cap = 0; n = 0; } } T_00af8410& operator[](int i) { return d[i]; } };
template <class T_00af8410> struct Pn_00af8410 { T_00af8410* p; u32 n; Pn_00af8410() : p(0), n(0) {} ~Pn_00af8410() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00af8410)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00af8410)); p = 0; n = 0; if (m) { p = (T_00af8410*)fn_00b2e4dc(m * sizeof(T_00af8410), 16); n = m; } } T_00af8410& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00af8410 { char c[K]; };
struct Bf_00af8410 { u32 n; char* p; Bf_00af8410() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00af8410(const char* s) : n(0) { p = dup(s, n); } ~Bf_00af8410() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
extern "C" { void fn_00c61e58(void*, const Op_00af8410&); void fn_00b49c4c(void*, Rx_00af8410*, void*); }
struct I_00af8410 { u16 a, b, c; u16 d; };
struct V_00af8410 { u32 p; u8 k, l; u16 y; u32 w; };
struct Q_00af8410 { char z[38]; u16 m; char y[308]; V_00af8410 v[1]; };
struct T_00af8410 { int z[50]; int l[6]; Q_00af8410* q; };
struct M_00af8410 { int z[2]; Rx_00af8410* o; int y; u32 n; I_00af8410* i; int x; u32 k; };
void f_00af8410(T_00af8410* t, M_00af8410* m) { fn_00c61e58(t->l, Op_00af8410(m->o)); int n = m->n; I_00af8410* i = m->i; u32 k = m->k; for (int j = 0; j != n; j++, i++) { Q_00af8410* q = t->q; if ((q->m >> (i->a - 1)) & 1) { V_00af8410* v = &q->v[i->a]; v->k = k; v->l = i->c; fn_00b49c4c(i, m->o, v); } } }
// as ._Z10f_00af8410P10T_00af8410P10M_00af8410 00af8410
