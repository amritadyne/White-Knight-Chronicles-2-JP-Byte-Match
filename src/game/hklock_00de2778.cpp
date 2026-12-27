extern "C" void stub_any();
#include "wkc2.h"
struct Mm_00de2778 { u32 f_0; };
extern __thread Mm_00de2778 tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
static inline void cp(float* x, const float* y, int n) { for (int i = 0; i < n; i++) x[i] = y[i]; }
struct Hk_00de2778 { float* d; int n; int cap; Hk_00de2778() : d(0), n(0), cap(0x80000000) {} Hk_00de2778& operator=(const Hk_00de2778& o) { if ((cap & 0x3fffffff) < o.n) { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * 4, 24); d = (float*)fn_00c8f588(tls_00bdd1b0_0.f_0, o.n * 4, 24); cap = o.n | (cap & 0x40000000); } n = o.n; cp(d, o.d, n); return *this; } };
struct Hk2_00de2778 : Hk_00de2778 {};
struct stub_Bs_00de2778 { stub_Bs_00de2778(int, int); virtual ~stub_Bs_00de2778(); int z[23]; };
struct T_00de2778 : stub_Bs_00de2778 { Hk_00de2778 a; u8 b; T_00de2778(int, const Hk2_00de2778& o); virtual ~T_00de2778(); };
T_00de2778::T_00de2778(int k, const Hk2_00de2778& o) : stub_Bs_00de2778(k, 0), b(0) { a = o; }
// as ._ZN10T_00de2778C1EiRK12Hk2_00de2778 00de2778
