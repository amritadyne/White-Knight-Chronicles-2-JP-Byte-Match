extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); }
struct stub_C { stub_C(); virtual ~stub_C(); };
struct Rx { int z[4]; int a, b; };
struct Op { Rx* p; Op(Rx* q) : p(q) { if (p) fn_00b2df78(p); } Op(const Op& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op() { if (p) { fn_00b2decc(p); p = 0; } } };
struct Of { void* p; int n; Of(const Of& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of() { if (p) { fn_00b2f4a0(p); p = 0; } } };
extern "C" void* fn_00bc8580(void*, void*, u32);
template <class T> struct Ar { u32 cap; u32 n; T** d; void rv(u32 m) { T** q = (T**)fn_00b2e4dc(m * 4, 16); fn_00bc8580(q, d, n * 4); if (d) fn_00b2e380(d, cap * 4); d = q; cap = m; } Ar() : cap(0), n(0), d(0) {} ~Ar() { if (d) { for (u32 i = 0; i < n; i++) ((Op*)d)[i].~Op(); fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } };
template <int K> struct Kt { char c[K]; };
template <class T> struct Pn { T* p; u32 n; Pn() : p(0), n(0) {} Pn(u32 m) : p(0), n(0) { rs(m); } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; if (m) p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } ~Pn() { if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; } T& operator[](int i) { return p[i]; } };
struct Bf { u32 n; char* p; Bf() : n(0), p(0) {} ~Bf() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct Tb { int z[5]; u32 n; };
extern "C" void* fn_00bc8580(void*, void*, u32);
struct L1 : stub_C { virtual ~L1() {} };
struct T : L1 { int z; Op h; Ar<void> a; T(const Op& o); virtual ~T(); };
T::T(const Op& o) : h(o) { a.rv(((Tb*)o.p)->n); }
// as ._ZN1TC1ERK2Op 00b25138
