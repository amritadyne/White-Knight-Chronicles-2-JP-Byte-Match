extern "C" void stub_any();
#include "wkc2.h"
struct Mm { u32 f_0; };
extern __thread Mm tls_00bdd1b0_0;
extern "C" { void fn_01057194(u32, void*, int, int); void* fn_01057264(u32, int, int); void fn_01057274(void*); void fn_010571c4(void*, int, int); }
template <class T> struct Hk { T* d; int n; int cap; Hk() : d(0), n(0), cap(0x80000000) {} T& operator[](int i) { return d[i]; } void ss(int m) { int c = cap & 0x3fffffff; if (c < m) { int c2 = c * 2; fn_010571c4(this, m < c2 ? c2 : m, sizeof(T)); } n = m; } Hk& operator=(const Hk& o) { if (o.n > (cap & 0x3fffffff)) { if (cap >= 0) fn_01057194(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T), 24); d = (T*)fn_01057264(tls_00bdd1b0_0.f_0, o.n * sizeof(T), 24); cap = o.n | (cap & 0x40000000); } n = o.n; cp(d, o.d, n); return *this; } static void cp(T* a, const T* b, int n) { for (int i = 0; i < n; i++) a[i] = b[i]; } };
struct Sk { int z[4]; int n; };
struct RO { u16 size; s16 refs; RO() : refs(1) {} virtual ~RO(); };
struct T : RO { Hk<void*> a, b; Hk<int> c; Sk* s; T(const Hk<void*>& x, const Hk<void*>& y, Sk* k); virtual ~T(); };
static inline void ar(Hk<void*>& h) { for (int i = 0; i < h.n; i++) if (h[i]) fn_01057274(h[i]); }
T::T(const Hk<void*>& x, const Hk<void*>& y, Sk* k) : s(k) { a = x; b = y; ar(a); ar(b); c.ss(k->n); for (int i = 0; i < k->n; i++) c[i] = i; }
// as ._ZN1TC1ERK2HkIPvES4_P2Sk 00fc9030
