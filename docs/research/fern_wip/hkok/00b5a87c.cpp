extern "C" void stub_any();
// the function starts at 12 mod 16 in the original file
__asm__(".text\n\tnop\n\tnop\n\tnop\n");
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C { stub_C(); virtual ~stub_C(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx;
struct Op { Rx* p; Op(Rx* q) : p(q) { if (p) fn_00b2df78(p); } Op() : p(0) {} Op(const Op& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op() { if (p) { fn_00b2decc(p); p = 0; } } Op& operator=(const Op& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of { void* p; int n; Of(const Of& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T> struct Ar { u32 cap; u32 n; T* d; Ar() : cap(0), n(0), d(0) {} ~Ar() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T(); fn_00b2e380(d, cap * sizeof(T)); d = 0; cap = 0; n = 0; } } T& operator[](int i) { return d[i]; } };
template <class T> struct Pn { T* p; u32 n; Pn() : p(0), n(0) {} ~Pn() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; if (m) { p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } } T& operator[](int i) { return p[i]; } };
template <int K> struct Kt { char c[K]; };
struct Bf { u32 n; char* p; Bf() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf(const char* s) : n(0) { p = dup(s, n); } ~Bf() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
extern "C" { extern void* gv; extern const char sA[], sB[], sC[]; extern u32 tb[]; int fn_00bc97a0(const char*, const char*) throw(); enum K2 { k2a, k2b, k2c, k2d }; enum K3 { k3a, k3b, k3c, k3d, k3e, k3h = 7 }; void fn_00b7e84c(void*, void**, void*, void*, K2, u8); void fn_00b76c14(void*, void*, void*); void fn_00b7abd4(void*, void**, void*); void fn_00b84d80(void*, u32); void fn_00b84d78(void*, u32); void fn_00b87b1c(void*, void**, K3, void*, u8); }
struct L1 : stub_C { int z; virtual ~L1() {} };
struct LB : L1, Bf { virtual ~LB() {} };
struct LD : LB { virtual ~LD() {} };
struct T : LD { void* a; T() : a(0) {} virtual ~T(); };
static inline K3 kf(const char* s) { if (s) { if (!fn_00bc97a0(s, sA)) return k3a; if (!fn_00bc97a0(s, sB)) return k3b; if (!fn_00bc97a0(s, sC)) return k3c; } return k3e; }
T* f(void*, void* x, void*, const char* s, const u8* c) { K3 k = kf(s); T* t = new T; u8 m = c ? c[3] : 0; fn_00b87b1c(gv, &t->a, k, x, m); return t; }
// as ._Z1fPvS_S_PKcPKh 00b5a87c
