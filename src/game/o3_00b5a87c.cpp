extern "C" void stub_any();
// the function starts at 12 mod 16 in the original file
__asm__(".text\n\tnop\n\tnop\n\tnop\n");
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C_00b5a87c { stub_C_00b5a87c(); virtual ~stub_C_00b5a87c(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx_00b5a87c;
struct Op_00b5a87c { Rx_00b5a87c* p; Op_00b5a87c(Rx_00b5a87c* q) : p(q) { if (p) fn_00b2df78(p); } Op_00b5a87c() : p(0) {} Op_00b5a87c(const Op_00b5a87c& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op_00b5a87c() { if (p) { fn_00b2decc(p); p = 0; } } Op_00b5a87c& operator=(const Op_00b5a87c& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of_00b5a87c { void* p; int n; Of_00b5a87c(const Of_00b5a87c& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of_00b5a87c() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T_00b5a87c> struct Ar_00b5a87c { u32 cap; u32 n; T_00b5a87c* d; Ar_00b5a87c() : cap(0), n(0), d(0) {} ~Ar_00b5a87c() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T_00b5a87c(); fn_00b2e380(d, cap * sizeof(T_00b5a87c)); d = 0; cap = 0; n = 0; } } T_00b5a87c& operator[](int i) { return d[i]; } };
template <class T_00b5a87c> struct Pn_00b5a87c { T_00b5a87c* p; u32 n; Pn_00b5a87c() : p(0), n(0) {} ~Pn_00b5a87c() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T_00b5a87c)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T_00b5a87c)); p = 0; n = 0; if (m) { p = (T_00b5a87c*)fn_00b2e4dc(m * sizeof(T_00b5a87c), 16); n = m; } } T_00b5a87c& operator[](int i) { return p[i]; } };
template <int K> struct Kt_00b5a87c { char c[K]; };
struct Bf_00b5a87c { u32 n; char* p; Bf_00b5a87c() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf_00b5a87c(const char* s) : n(0) { p = dup(s, n); } ~Bf_00b5a87c() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
extern "C" { extern void* gv; extern const char sA[], sB[], sC[]; extern u32 tb[]; int fn_00bc97a0(const char*, const char*) throw(); enum K2 { k2a, k2b, k2c, k2d }; enum K3 { k3a, k3b, k3c, k3d, k3e, k3h = 7 }; void fn_00b7e84c(void*, void**, void*, void*, K2, u8); void fn_00b76c14(void*, void*, void*); void fn_00b7abd4(void*, void**, void*); void fn_00b84d80(void*, u32); void fn_00b84d78(void*, u32); void fn_00b87b1c(void*, void**, K3, void*, u8); }
struct L1_00b5a87c : stub_C_00b5a87c { int z; virtual ~L1_00b5a87c() {} };
struct LB_00b5a87c : L1_00b5a87c, Bf_00b5a87c { virtual ~LB_00b5a87c() {} };
struct LD_00b5a87c : LB_00b5a87c { virtual ~LD_00b5a87c() {} };
struct T_00b5a87c : LD_00b5a87c { void* a; T_00b5a87c() : a(0) {} virtual ~T_00b5a87c(); };
static inline K3 kf(const char* s) { if (s) { if (!fn_00bc97a0(s, sA)) return k3a; if (!fn_00bc97a0(s, sB)) return k3b; if (!fn_00bc97a0(s, sC)) return k3c; } return k3e; }
T_00b5a87c* f_00b5a87c(void*, void* x, void*, const char* s, const u8* c) { K3 k = kf(s); T_00b5a87c* t = new T_00b5a87c; u8 m = c ? c[3] : 0; fn_00b87b1c(gv, &t->a, k, x, m); return t; }
// as ._Z10f_00b5a87cPvS_S_PKcPKh 00b5a87c
