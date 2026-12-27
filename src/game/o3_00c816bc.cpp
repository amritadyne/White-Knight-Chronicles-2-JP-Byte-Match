extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Op_00c816bc { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op_00c816bc() { clr(); } };
template <int K> struct Pn_00c816bc { void* p; u32 n; void clr() { if (p) fn_00b2e380(p, n * K); p = 0; n = 0; } ~Pn_00c816bc() { clr(); } };
struct stub_C_00c816bc { virtual ~stub_C_00c816bc(); int z; };
struct T_00c816bc : stub_C_00c816bc { int z0[4]; Pn_00c816bc<4> m0; int z1[2]; Op_00c816bc m1; int z2[1]; Op_00c816bc m2; virtual ~T_00c816bc(); };
T_00c816bc::~T_00c816bc() {}
// as ._ZN10T_00c816bcD1Ev 00c816bc
