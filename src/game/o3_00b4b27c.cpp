extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32); int fn_00bc8710(const char*); void fn_00bc87a0(char*, const char*); }
struct stub_C_00b4b27c { stub_C_00b4b27c(); int zz; virtual ~stub_C_00b4b27c(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00b4b27c;
struct Op_00b4b27c { Rx_00b4b27c* p; Op_00b4b27c(Rx_00b4b27c* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b4b27c() : p(0) {} Op_00b4b27c(const Op_00b4b27c& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b4b27c() { if (p) { fn_00b2decc(p); p = 0; } } Op_00b4b27c& operator=(const Op_00b4b27c& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00b4b27c { void* p; int n; Of_00b4b27c(const Of_00b4b27c& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b4b27c() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b4b27c> struct Ar_00b4b27c { u32 cap; u32 n; T_00b4b27c* d; Ar_00b4b27c() : cap(0), n(0), d(0) {} ~Ar_00b4b27c() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00b4b27c(); fn_00b2e380(d, cap * sizeof(T_00b4b27c)); d = 0; cap = 0; n = 0; } } T_00b4b27c& operator[](int i) { return d[i]; } };
template <class T_00b4b27c> struct Pn_00b4b27c { T_00b4b27c* p; u32 n; Pn_00b4b27c() : p(0), n(0) {} ~Pn_00b4b27c() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00b4b27c)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00b4b27c)); p = 0; n = 0; if (m) { p = (T_00b4b27c*)fn_00b2e4dc(m * sizeof(T_00b4b27c), 16); n = m; } } T_00b4b27c& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00b4b27c { char c[K]; };
struct Bf_00b4b27c { u32 n; char* p; Bf_00b4b27c() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00b4b27c(const char* s) : n(0) { p = dup(s, n); } ~Bf_00b4b27c() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
static inline int mp(u32 k) { switch (k) { case 1: return 1; case 7: return 7; case 5: return 5; case 4: return 4; case 3: return 3; case 2: return 2; } return 6; }
struct M0_00b4b27c : stub_C_00b4b27c { virtual ~M0_00b4b27c() {} };
struct M1_00b4b27c : M0_00b4b27c { virtual ~M1_00b4b27c() {} };
struct L1_00b4b27c : M1_00b4b27c { int b, a; L1_00b4b27c(int y, int z) : b(z), a(y) {} virtual ~L1_00b4b27c() {} };
struct T_00b4b27c : L1_00b4b27c { int t; T_00b4b27c(int k, int y, int z) : L1_00b4b27c(y, z), t(mp(k)) {} virtual ~T_00b4b27c(); };
T_00b4b27c* f_00b4b27c(void*, int k, int y, int z) { return new T_00b4b27c(k, y, z); }
// as ._Z10f_00b4b27cPviii 00b4b27c
