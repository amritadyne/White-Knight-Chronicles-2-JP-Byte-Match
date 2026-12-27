extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
template <int K> struct Pn_00c8348c { void* p; u32 n; void clr() { if (p) fn_00b2e380(p, n * K); p = 0; n = 0; } ~Pn_00c8348c() { clr(); } };
struct stub_C_00c8348c { virtual ~stub_C_00c8348c(); int z; };
struct T_00c8348c : stub_C_00c8348c { Pn_00c8348c<4> m0; virtual ~T_00c8348c(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 16); } };
T_00c8348c::~T_00c8348c() {}
// as ._ZN10T_00c8348cD0Ev 00c8348c
