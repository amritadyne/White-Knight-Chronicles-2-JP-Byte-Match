extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Op_00c81564 { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op_00c81564() { clr(); } };
template <int K> struct Pn_00c81564 { void* p; u32 n; void clr() { if (p) fn_00b2e380(p, n * K); p = 0; n = 0; } ~Pn_00c81564() { clr(); } };
struct stub_C_00c81564 { virtual ~stub_C_00c81564(); int z; };
struct T_00c81564 : stub_C_00c81564 { int z0[4]; Pn_00c81564<4> m0; int z1[2]; Op_00c81564 m1; int z2[1]; Op_00c81564 m2; virtual ~T_00c81564(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 52); } };
T_00c81564::~T_00c81564() {}
// as ._ZN10T_00c81564D0Ev 00c81564
