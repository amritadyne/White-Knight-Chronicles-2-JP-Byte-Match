extern "C" void stub_any();
#include "wkc2.h"
struct Mm_00de10f8 { u32 f_0; };
extern __thread Mm_00de10f8 tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
static inline void cp(s16* x, const s16* y, int n) { for (int i = 0; i < n; i++) x[i] = y[i]; }
struct Hk_00de10f8 { s16* d; int n; int cap; Hk_00de10f8() : d(0), n(0), cap(0x80000000) {} Hk_00de10f8& operator=(const Hk_00de10f8& o) { if ((cap & 0x3fffffff) < o.n) { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * 2, 24); d = (s16*)fn_00c8f588(tls_00bdd1b0_0.f_0, o.n * 2, 24); cap = o.n | (cap & 0x40000000); } n = o.n; cp(d, o.d, n); return *this; } };
struct Hk2_00de10f8 : Hk_00de10f8 {};
struct stub_Bs_00de10f8 { stub_Bs_00de10f8(int, int); virtual ~stub_Bs_00de10f8(); int z[23]; };
struct T_00de10f8 : stub_Bs_00de10f8 { Hk_00de10f8 a; u8 b; float x, y; T_00de10f8(int, const Hk2_00de10f8& o, float, float); virtual ~T_00de10f8(); };
T_00de10f8::T_00de10f8(int k, const Hk2_00de10f8& o, float x_, float y_) : stub_Bs_00de10f8(k, 1), b(0) { a = o; y = y_; x = x_; }
// as ._ZN10T_00de10f8C1EiRK12Hk2_00de10f8ff 00de10f8
