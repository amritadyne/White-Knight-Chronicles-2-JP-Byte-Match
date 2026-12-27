extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Bf_00b0c80c { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf_00b0c80c() { clr(); } };
template <int K> struct Pn_00b0c80c { void* p; u32 n; void clr() { if (p) fn_00b2e380(p, n * K); p = 0; n = 0; } ~Pn_00b0c80c() { clr(); } };
struct stub_C_00b0c80c { virtual ~stub_C_00b0c80c(); int z; };
struct L0_00b0c80c : stub_C_00b0c80c {  virtual ~L0_00b0c80c() {} };
struct T_00b0c80c : L0_00b0c80c { Bf_00b0c80c m0; int z1[3]; Pn_00b0c80c<2> m1; virtual ~T_00b0c80c(); };
T_00b0c80c::~T_00b0c80c() {}
// as ._ZN10T_00b0c80cD1Ev 00b0c80c
