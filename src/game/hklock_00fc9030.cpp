extern "C" void stub_any();
#include "wkc2.h"
struct Mm_00fc9030 { u32 f_0; };
extern __thread Mm_00fc9030 tls_00bdd1b0_0;
extern "C" { void fn_01057194(u32, void*, int, int); void* fn_01057264(u32, int, int); void fn_01057274(void*); void fn_010571c4(void*, int, int); }
template <class T_00fc9030> struct Hk_00fc9030 { T_00fc9030* d; int n; int cap; Hk_00fc9030() : d(0), n(0), cap(0x80000000) {} T_00fc9030& operator[](int i) { return d[i]; } void ss(int m) { int c = cap & 0x3fffffff; if (c < m) { int c2 = c * 2; fn_010571c4(this, m < c2 ? c2 : m, sizeof(T_00fc9030)); } n = m; } Hk_00fc9030& operator=(const Hk_00fc9030& o) { if (o.n > (cap & 0x3fffffff)) { if (cap >= 0) fn_01057194(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T_00fc9030), 24); d = (T_00fc9030*)fn_01057264(tls_00bdd1b0_0.f_0, o.n * sizeof(T_00fc9030), 24); cap = o.n | (cap & 0x40000000); } n = o.n; cp(d, o.d, n); return *this; } static void cp(T_00fc9030* a, const T_00fc9030* b, int n) { for (int i = 0; i < n; i++) a[i] = b[i]; } };
struct Sk_00fc9030 { int z[4]; int n; };
struct RO_00fc9030 { u16 size; s16 refs; RO_00fc9030() : refs(1) {} virtual ~RO_00fc9030(); };
struct T_00fc9030 : RO_00fc9030 { Hk_00fc9030<void*> a, b; Hk_00fc9030<int> c; Sk_00fc9030* s; T_00fc9030(const Hk_00fc9030<void*>& x, const Hk_00fc9030<void*>& y, Sk_00fc9030* k); virtual ~T_00fc9030(); };
static inline void ar(Hk_00fc9030<void*>& h) { for (int i = 0; i < h.n; i++) if (h[i]) fn_01057274(h[i]); }
T_00fc9030::T_00fc9030(const Hk_00fc9030<void*>& x, const Hk_00fc9030<void*>& y, Sk_00fc9030* k) : s(k) { a = x; b = y; ar(a); ar(b); c.ss(k->n); for (int i = 0; i < k->n; i++) c[i] = i; }
// as ._ZN10T_00fc9030C1ERK11Hk_00fc9030IPvES4_P11Sk_00fc9030 00fc9030
