extern "C" void stub_any();
extern "C" void stub_pad() { __asm__ volatile ("nop");  }
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C_00b27f08 { stub_C_00b27f08(); virtual ~stub_C_00b27f08(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00b27f08;
struct Op_00b27f08 { Rx_00b27f08* p; Op_00b27f08(Rx_00b27f08* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b27f08() : p(0) {} Op_00b27f08(const Op_00b27f08& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b27f08() { if (p) { fn_00b2decc(p); p = 0; } } Op_00b27f08& operator=(const Op_00b27f08& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00b27f08 { void* p; int n; Of_00b27f08(const Of_00b27f08& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b27f08() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b27f08> struct Ar_00b27f08 { u32 cap; u32 n; T_00b27f08* d; Ar_00b27f08() : cap(0), n(0), d(0) {} ~Ar_00b27f08() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00b27f08(); fn_00b2e380(d, cap * sizeof(T_00b27f08)); d = 0; cap = 0; n = 0; } } void cl() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00b27f08(); n = 0; } } T_00b27f08& operator[](int i) { return d[i]; } };
template <class T_00b27f08> struct Pn_00b27f08 { T_00b27f08* p; u32 n; Pn_00b27f08() : p(0), n(0) {} ~Pn_00b27f08() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00b27f08)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00b27f08)); p = 0; n = 0; if (m) { p = (T_00b27f08*)fn_00b2e4dc(m * sizeof(T_00b27f08), 16); n = m; } } T_00b27f08& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00b27f08 { char c[K]; };
struct Bf_00b27f08 { u32 n; char* p; Bf_00b27f08() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00b27f08(const char* s) : n(0) { p = dup(s, n); } ~Bf_00b27f08() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
extern "C" void fn_00b2ac1c(void*, u32);
struct Gs_00b27f08 { int c; int b; }; extern Gs_00b27f08 gv_a;
static inline void fr(void* p, u32 n) { if (p) { gv_a.b -= n; gv_a.c--; fn_00b2e380(p, n); } }
struct Mb_00b27f08 { void* p; u32 n; void clr() { fr(p, n); p = 0; } ~Mb_00b27f08() { if (p) fr(p, n); } };
struct El_00b27f08 { int a, b; void* p; u32 n; int w[8]; ~El_00b27f08() { fr(p, n); } };
union Ky_00b27f08 { struct { u16 i; u16 g; }; u32 w; };
struct Nd_00b27f08 { u8 st; u8 fl; u16 g; Ar_00b27f08<El_00b27f08> a; void* p; u32 n; int id; int w[3]; void rs() { st = 0; g = 0; id = -1; fr(p, n); p = 0; a.cl(); } };
struct Pl_00b27f08 { int a, b; char x[768]; Nd_00b27f08 e[128]; u16 c; u16 fl[128]; u8 z; Nd_00b27f08* at2(u16 i) { Nd_00b27f08* r = 0; if (i <= 127) r = &e[i]; return r; } Nd_00b27f08* at(Ky_00b27f08 k) { Nd_00b27f08* r = 0; if (k.i <= 127) r = &e[k.i]; return r; } void put(u16 k) { if (k != 0xffff && c != 0) { c--; fl[c] = k; } else __asm__ volatile ("tw 31,1,1"); } };
void f_00b27f08(Pl_00b27f08** h, Ky_00b27f08* k) { Pl_00b27f08* p = *h; Nd_00b27f08* r = 0; u16 i = k->i; if (i <= 127) r = &p->e[i]; if (r->g != k->g) __asm__ volatile ("tw 31,1,1"); if (!r->fl) { fn_00b2ac1c((char*)p + 8, r->id); r->fl = 1; } r->rs(); p->put(i); }
extern "C" void stub_end() {}
// as ._Z10f_00b27f08PP11Pl_00b27f08P11Ky_00b27f08 00b27f08
