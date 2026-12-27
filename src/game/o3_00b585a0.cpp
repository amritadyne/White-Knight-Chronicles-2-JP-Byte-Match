#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C_00b585a0 { stub_C_00b585a0(); virtual ~stub_C_00b585a0(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00b585a0;
struct Op_00b585a0 { Rx_00b585a0* p; Op_00b585a0(Rx_00b585a0* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b585a0() : p(0) {} Op_00b585a0(const Op_00b585a0& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b585a0() { if (p) { fn_00b2decc(p); p = 0; } } Op_00b585a0& operator=(const Op_00b585a0& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00b585a0 { void* p; int n; Of_00b585a0(const Of_00b585a0& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b585a0() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b585a0> struct Ar_00b585a0 { u32 cap; u32 n; T_00b585a0* d; Ar_00b585a0() : cap(0), n(0), d(0) {} ~Ar_00b585a0() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00b585a0(); fn_00b2e380(d, cap * sizeof(T_00b585a0)); d = 0; cap = 0; n = 0; } } T_00b585a0& operator[](int i) { return d[i]; } };
template <class T_00b585a0> struct Pn_00b585a0 { T_00b585a0* p; u32 n; Pn_00b585a0() : p(0), n(0) {} ~Pn_00b585a0() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00b585a0)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00b585a0)); p = 0; n = 0; if (m) { p = (T_00b585a0*)fn_00b2e4dc(m * sizeof(T_00b585a0), 16); n = m; } } T_00b585a0& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00b585a0 { char c[K]; };
struct Bf_00b585a0 { u32 n; char* p; Bf_00b585a0() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00b585a0(const char* s) : n(0) { p = dup(s, n); } ~Bf_00b585a0() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
extern "C" { struct D_00b585a0 { u8 a; char z[7]; u16 c, d; char y[2]; u8 e; u32 f, g; }; D_00b585a0* fn_00b63400(void*); u8 fn_00b7798c(int); struct Sm_00b585a0; void fn_00b7b0e8(void*, u8, Sm_00b585a0*); void fn_00b78d88(void*, Sm_00b585a0*); int fn_00b8313c(void*); }
struct SB_00b585a0 {  virtual ~SB_00b585a0() {} };
struct Sm_00b585a0 : SB_00b585a0 { u8 z, k; u32 a, b; u16 c, d; u8 e, g; Sm_00b585a0(u8 kk, u8 gg, D_00b585a0* d) { k = kk; g = gg; b = d->f; c = d->c; this->d = d->d; a = d->g; e = d->e; z = 0; } virtual ~Sm_00b585a0() {} };
struct Q_00b585a0 { int z[23]; char* p; };
struct T_00b585a0 { int z; Q_00b585a0* q; int y[2]; Op_00b585a0 h[4]; Op_00b585a0 k; };
static inline void sw(Q_00b585a0* q, int i, void* p) { if (p) { D_00b585a0* d = fn_00b63400(p); Sm_00b585a0 s(fn_00b7798c(d->a & 159), (d->a & 32) ? 1 : 2, d); fn_00b7b0e8(q, i, &s); } else fn_00b7b0e8(q, i, 0); }
void f_00b585a0(const T_00b585a0* t_c, u8 i, void* p) { T_00b585a0* t = (T_00b585a0*)t_c; Q_00b585a0* q = t->q; sw(q, i, p); fn_00b8313c(q->p + 104); t->h[i] = Op_00b585a0(0); }
// as ._Z10f_00b585a0PK10T_00b585a0hPv 00b585a0
