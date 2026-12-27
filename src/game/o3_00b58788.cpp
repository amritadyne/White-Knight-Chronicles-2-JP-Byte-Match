extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C_00b58788 { stub_C_00b58788(); virtual ~stub_C_00b58788(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00b58788;
struct Op_00b58788 { Rx_00b58788* p; Op_00b58788(Rx_00b58788* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b58788() : p(0) {} Op_00b58788(const Op_00b58788& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b58788() { if (p) { fn_00b2decc(p); p = 0; } } Op_00b58788& operator=(const Op_00b58788& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00b58788 { void* p; s8 n; Of_00b58788(const Of_00b58788& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b58788() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b58788> struct Ar_00b58788 { u8 cap; u8 n; T_00b58788* d; Ar_00b58788() : cap(0), n(0), d(0) {} ~Ar_00b58788() { if (d) { for (s8 i = 0; i < n; i++) d[i].~T_00b58788(); fn_00b2e380(d, cap * sizeof(T_00b58788)); d = 0; cap = 0; n = 0; } } T_00b58788& operator[](s8 i) { return d[i]; } };
template <class T_00b58788> struct Pn_00b58788 { T_00b58788* p; u8 n; Pn_00b58788() : p(0), n(0) {} ~Pn_00b58788() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00b58788)); p = 0; n = 0; } void rs(s8 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00b58788)); p = 0; n = 0; if (m) { p = (T_00b58788*)fn_00b2e4dc(m * sizeof(T_00b58788), 16); n = m; } } T_00b58788& operator[](u8 i) { return p[i]; } };
template <int K> struct Kt_00b58788 { char c[K]; };
struct Bf_00b58788 { u32 n; char* p; Bf_00b58788() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; u8 m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00b58788(const char* s) : n(0) { p = dup(s, n); } ~Bf_00b58788() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
extern "C" { void fn_00b84d8c(void*, void**); void fn_00b78d88(void*, void*); void fn_00b7b0e8(void*, u8, void*); void fn_00b8313c(void*); }
struct Rx_00b58788 { int z[4]; void* q; };
struct G_00b58788 { int z[23]; char* w; };
static inline void gt(const Op_00b58788& o, void** l) { *l = 0; if (o.p) fn_00b84d8c(o.p->q, l); }
static inline void* gu(const Op_00b58788& o) { void* l = 0; if (o.p) fn_00b84d8c(o.p->q, &l); return l; }
static inline void* gv(Rx_00b58788* p) { void* l = 0; if (p) fn_00b84d8c(p->q, &l); return l; }
struct T_00b58788 { s8 z; G_00b58788* g; int y[2]; Op_00b58788 h[4]; };
struct G_tw_00b58788 : G_00b58788 {};
struct T_tw_00b58788 : T_00b58788 {};
void f_00b58788(T_00b58788* t, u32 k, const Op_00b58788& o) { T_tw_00b58788* t_q = (T_tw_00b58788*)t; void* l = 0; G_00b58788* g = t_q->g; G_tw_00b58788* g_q = (G_tw_00b58788*)g; if (o.p) fn_00b84d8c(o.p->q, &l); fn_00b7b0e8(g, k, l); fn_00b8313c(104 + g->w); t_q->h[k] = o; }
// as ._Z10f_00b58788P10T_00b58788jRK11Op_00b58788 00b58788
