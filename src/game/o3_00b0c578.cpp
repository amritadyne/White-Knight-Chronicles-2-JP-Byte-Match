extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Bf_00b0c578 { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf_00b0c578() { clr(); } };
template <int K> struct Pn_00b0c578 { void* p; u32 n; void clr() { if (p) fn_00b2e380(p, n * K); p = 0; n = 0; } ~Pn_00b0c578() { clr(); } };
struct stub_C_00b0c578 { virtual ~stub_C_00b0c578(); int z; };
struct L0_00b0c578 : stub_C_00b0c578 {  virtual ~L0_00b0c578() {} };
struct T_00b0c578 : L0_00b0c578 { Bf_00b0c578 m0; int z1[3]; Pn_00b0c578<2> m1; virtual ~T_00b0c578(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 36); } };
T_00b0c578::~T_00b0c578() {}
// as ._ZN10T_00b0c578D0Ev 00b0c578
