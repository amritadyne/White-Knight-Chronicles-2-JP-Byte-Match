extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
template <int K> struct Pn_00c820c4 { void* p; u32 n; void clr() { if (p) fn_00b2e380(p, n * K); p = 0; n = 0; } ~Pn_00c820c4() { clr(); } };
struct stub_C_00c820c4 { virtual ~stub_C_00c820c4(); int z; };
struct T_00c820c4 : stub_C_00c820c4 { Pn_00c820c4<4> m0; virtual ~T_00c820c4(); };
T_00c820c4::~T_00c820c4() {}
// as ._ZN10T_00c820c4D1Ev 00c820c4
