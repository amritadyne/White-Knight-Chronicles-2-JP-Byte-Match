#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C { stub_C(); virtual ~stub_C(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx;
struct Op { Rx* p; Op(Rx* q) : p(q) { if (p) fn_00b2df78(p); } Op() : p(0) {} Op(const Op& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op() { if (p) { fn_00b2decc(p); p = 0; } } Op& operator=(const Op& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of { void* p; u32 n; Of(const Of& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T> struct Ar { u32 cap; u32 n; T* d; Ar() : cap(0), n(0), d(0) {} ~Ar() { if (d) { for (s8 i = 0; i < n; i++) d[i].~T(); fn_00b2e380(d, cap * sizeof(T)); d = 0; cap = 0; n = 0; } } T& operator[](int i) { return d[i]; } };
template <class T> struct Pn { T* p; s8 n; Pn() : p(0), n(0) {} ~Pn() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; } void rs(u8 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; if (m) { p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } } T& operator[](u8 i) { return p[i]; } };
template <int K> struct Kt { char c[K]; };
struct Bf { u32 n; char* p; Bf() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; u8 m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf(const char* s) : n(0) { p = dup(s, n); } ~Bf() { char* q = p; u8 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct Rx { int z[4]; void* q; };
extern "C" { extern void* gv; extern const char sA[], sB[], sC[]; extern u32 tb[]; int fn_00bc97a0(const char*, const char*) throw(); enum K2 { k2a, k2b, k2c, k2d }; enum K3 { k3a, k3b, k3c, k3d, k3e, k3h = 7 }; void fn_00b7e84c(void*, void**, void*, void*, K2, u8); void fn_00b76c14(void*, void*, void*); void fn_00b7abd4(void*, void**, void*); void fn_00b84d80(void*, u32); void fn_00b84d78(void*, u32); void fn_00b87b1c(void*, void**, K3, void*, u8); }
struct L1 : stub_C { u8 z; virtual ~L1() {} };
struct LB : L1, Bf { virtual ~LB() {} };
struct LD : LB { virtual ~LD() {} };
struct T : LD { void* a; T() : a(0) {} virtual ~T(); };
static inline u32 rm(int k) { if (k == 25) return 43667; return 43748; }
static inline u32 rn(int k) { return k == 25 ? 43667 : 43748; }
static inline u32 an(u32 a, u32 b) { return a & b; }
struct Fl { u32 v; Fl(u32 x) : v(x) {} Fl operator&(const Fl& o) const { return Fl(v & o.v); } };
static inline void sr(void* a, u32 r, u32 m) { fn_00b84d78(a, r & m); }
static inline void sq(void* a, u32 r) { u32 m = 43767; fn_00b84d78(a, r & m); }
static const u32 gm = 43767;
T* f(void*, Rx* o, int k) { T* t = new T; fn_00b7abd4(gv, &t->a, o->q); fn_00b84d80(t->a, tb[k]); if (k == 25) sr(t->a, 43667, 43767); else sr(t->a, 43748, 43767); return t; }
// as ._Z1fPvP2Rxi 00b5ac68
