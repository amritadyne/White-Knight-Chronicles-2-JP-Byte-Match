extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C_00b5a434 { stub_C_00b5a434(); virtual ~stub_C_00b5a434(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00b5a434;
struct Op_00b5a434 { Rx_00b5a434* p; Op_00b5a434(Rx_00b5a434* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b5a434() : p(0) {} Op_00b5a434(const Op_00b5a434& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b5a434() { if (p) { fn_00b2decc(p); p = 0; } } Op_00b5a434& operator=(const Op_00b5a434& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00b5a434 { void* p; int n; Of_00b5a434(const Of_00b5a434& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b5a434() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b5a434> struct Ar_00b5a434 { u32 cap; u32 n; T_00b5a434* d; Ar_00b5a434() : cap(0), n(0), d(0) {} ~Ar_00b5a434() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00b5a434(); fn_00b2e380(d, cap * sizeof(T_00b5a434)); d = 0; cap = 0; n = 0; } } T_00b5a434& operator[](int i) { return d[i]; } };
template <class T_00b5a434> struct Pn_00b5a434 { T_00b5a434* p; u32 n; Pn_00b5a434() : p(0), n(0) {} ~Pn_00b5a434() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00b5a434)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00b5a434)); p = 0; n = 0; if (m) { p = (T_00b5a434*)fn_00b2e4dc(m * sizeof(T_00b5a434), 16); n = m; } } T_00b5a434& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00b5a434 { char c[K]; };
struct Bf_00b5a434 { u32 n; char* p; Bf_00b5a434() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00b5a434(const char* s) : n(0) { p = dup(s, n); } ~Bf_00b5a434() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
extern "C" { extern void* gv; void fn_00b7e554(void*, void**, void*, u8); void fn_00b895d8(void*, void*, void*); int fn_00b7ae68(void*, void**, void*, void*); void fn_00b7e1f8(void*, void**, void*); void fn_00b7fb54(void*, void**, void*, void*); }
struct L1_00b5a434 : stub_C_00b5a434 { int z; virtual ~L1_00b5a434() {} };
struct LC_00b5a434 : L1_00b5a434 { virtual ~LC_00b5a434() {} };
struct LB_00b5a434 : LC_00b5a434, Bf_00b5a434 { virtual ~LB_00b5a434() {} };
struct T_00b5a434 : LB_00b5a434 { void* a; void* b; T_00b5a434() : a(0) {} virtual ~T_00b5a434(); };
T_00b5a434* f_00b5a434(void*, void* x, void* y) { void* g = gv; T_00b5a434* t = new T_00b5a434; fn_00b7ae68(g, &t->a, x, y); fn_00b7e1f8(g, &t->b, t->a); return t; }
// as ._Z10f_00b5a434PvS_S_ 00b5a434
