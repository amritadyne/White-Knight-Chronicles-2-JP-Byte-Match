extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C_00b1793c { stub_C_00b1793c(); virtual ~stub_C_00b1793c(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00b1793c;
struct Op_00b1793c { Rx_00b1793c* p; Op_00b1793c(Rx_00b1793c* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b1793c() : p(0) {} Op_00b1793c(const Op_00b1793c& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b1793c() { if (p) { fn_00b2decc(p); p = 0; } } Op_00b1793c& operator=(const Op_00b1793c& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00b1793c { void* p; int n; Of_00b1793c(const Of_00b1793c& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b1793c() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b1793c> struct Ar_00b1793c { u32 cap; u32 n; T_00b1793c* d; Ar_00b1793c() : cap(0), n(0), d(0) {} ~Ar_00b1793c() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00b1793c(); fn_00b2e380(d, cap * sizeof(T_00b1793c)); d = 0; cap = 0; n = 0; } } T_00b1793c& operator[](int i) { return d[i]; } };
template <class T_00b1793c> struct Pn_00b1793c { T_00b1793c* p; u32 n; Pn_00b1793c() : p(0), n(0) {} ~Pn_00b1793c() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00b1793c)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00b1793c)); p = 0; n = 0; if (m) { p = (T_00b1793c*)fn_00b2e4dc(m * sizeof(T_00b1793c), 16); n = m; } } T_00b1793c& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00b1793c { char c[K]; };
struct Bf_00b1793c { u32 n; char* p; Bf_00b1793c() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00b1793c(const char* s) : n(0) { p = dup(s, n); } ~Bf_00b1793c() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct Rd_00b1793c { virtual void v0(); virtual void v1(); virtual void v2(); virtual bool nx(int); virtual void en(); virtual void lv(); virtual int kd(); virtual int v7(); virtual int v8(); virtual int v9(); virtual int v10(); virtual int v11(); virtual int v12(); virtual int v13(); virtual const char* st(); virtual int v15(); virtual int v16(); virtual int v17(); };
extern "C" void fn_00c701d4(void*, Bf_00b1793c*);
static inline Bf_00b1793c* ad(const Bf_00b1793c& b) { return (Bf_00b1793c*)&b; }
struct T_00b1793c { char x[28]; int l; };
void f_00b1793c(int, Rd_00b1793c* r, T_00b1793c* t) { r->en(); while (r->nx(0)) { switch (r->kd()) { case 51: { fn_00c701d4(&t->l, ad(Bf_00b1793c(r->st()))); break; } } } r->lv(); }
// as ._Z10f_00b1793ciP11Rd_00b1793cP10T_00b1793c 00b1793c
