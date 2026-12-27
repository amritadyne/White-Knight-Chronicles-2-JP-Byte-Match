extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Bf_00c65a6c { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf_00c65a6c() { clr(); } };
template <int K> struct Av_00c65a6c { u32 cap; u32 n; void* d; void clr() { if (d) { fn_00b2e380(d, cap * K); d = 0; cap = 0; n = 0; } } ~Av_00c65a6c() { clr(); } };
struct stub_C_00c65a6c { virtual ~stub_C_00c65a6c(); int z; };
struct L0_00c65a6c : stub_C_00c65a6c { Bf_00c65a6c m0; virtual ~L0_00c65a6c() {} };
struct L1_00c65a6c : L0_00c65a6c {  virtual ~L1_00c65a6c() {} };
struct T_00c65a6c : L1_00c65a6c { int z0[16]; Av_00c65a6c<16> m0; Av_00c65a6c<16> m1; virtual ~T_00c65a6c(); };
T_00c65a6c::~T_00c65a6c() {}
// as ._ZN10T_00c65a6cD1Ev 00c65a6c
