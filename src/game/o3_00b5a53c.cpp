extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C_00b5a53c { stub_C_00b5a53c(); virtual ~stub_C_00b5a53c(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00b5a53c;
struct Op_00b5a53c { Rx_00b5a53c* p; Op_00b5a53c(Rx_00b5a53c* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b5a53c() : p(0) {} Op_00b5a53c(const Op_00b5a53c& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b5a53c() { if (p) { fn_00b2decc(p); p = 0; } } Op_00b5a53c& operator=(const Op_00b5a53c& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00b5a53c { void* p; int n; Of_00b5a53c(const Of_00b5a53c& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b5a53c() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b5a53c> struct Ar_00b5a53c { u32 cap; u32 n; T_00b5a53c* d; Ar_00b5a53c() : cap(0), n(0), d(0) {} ~Ar_00b5a53c() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00b5a53c(); fn_00b2e380(d, cap * sizeof(T_00b5a53c)); d = 0; cap = 0; n = 0; } } T_00b5a53c& operator[](int i) { return d[i]; } };
template <class T_00b5a53c> struct Pn_00b5a53c { T_00b5a53c* p; u32 n; Pn_00b5a53c() : p(0), n(0) {} ~Pn_00b5a53c() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00b5a53c)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00b5a53c)); p = 0; n = 0; if (m) { p = (T_00b5a53c*)fn_00b2e4dc(m * sizeof(T_00b5a53c), 16); n = m; } } T_00b5a53c& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00b5a53c { char c[K]; };
struct Bf_00b5a53c { u32 n; char* p; Bf_00b5a53c() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00b5a53c(const char* s) : n(0) { p = dup(s, n); } ~Bf_00b5a53c() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
extern "C" { extern void* gv; void fn_00b7e554(void*, void**, void*, u8); void fn_00b895d8(void*, void*, void*); void fn_00b7ae68(void*, void**, void*, void*); void fn_00b7e1f8(void*, void**, void*); void fn_00b7fb54(void*, void**, void*, void*); }
struct L1_00b5a53c : stub_C_00b5a53c { int z; virtual ~L1_00b5a53c() {} };
struct LB_00b5a53c : L1_00b5a53c {  virtual ~LB_00b5a53c() {} };
struct T_00b5a53c : LB_00b5a53c { void* a;  T_00b5a53c() { a = 0; } virtual ~T_00b5a53c(); };
T_00b5a53c* f_00b5a53c(void*, void* x, void* y, const u8* s) { T_00b5a53c* t = new T_00b5a53c; u8 m = s ? s[3] : 0; fn_00b7e554(gv, &t->a, y, m); fn_00b895d8(t->a, x, y); return t; }
// as ._Z10f_00b5a53cPvS_S_PKh 00b5a53c
