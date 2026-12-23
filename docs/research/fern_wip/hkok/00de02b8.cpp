extern "C" void stub_any();
#include "wkc2.h"
struct Mm { u32 f_0; };
extern __thread Mm tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
static inline void cp(s16* x, const s16* y, int n) { for (int i = 0; i < n; i++) x[i] = y[i]; }
struct Hk { s16* d; int n; int cap; Hk() : d(0), n(0), cap(0x80000000) {} Hk& operator=(const Hk& o) { if ((cap & 0x3fffffff) < o.n) { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * 2, 24); d = (s16*)fn_00c8f588(tls_00bdd1b0_0.f_0, o.n * 2, 24); cap = o.n | (cap & 0x40000000); } n = o.n; cp(d, o.d, n); return *this; } };
struct Hk2 : Hk {};
struct stub_Bs { stub_Bs(int, int); virtual ~stub_Bs(); int z[23]; };
struct T : stub_Bs { Hk a; u8 b; float x, y; T(int, const Hk2& o, float, float); virtual ~T(); };
T::T(int k, const Hk2& o, float x_, float y_) : stub_Bs(k, 1), b(0) { a = o; y = y_; x = x_; }
// as ._ZN1TC1EiRK3Hk2ff 00de02b8
