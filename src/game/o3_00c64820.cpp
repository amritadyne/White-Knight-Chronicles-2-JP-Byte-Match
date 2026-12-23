extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Bf_00c64820 { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf_00c64820() { clr(); } };
struct stub_C_00c64820 { virtual ~stub_C_00c64820(); int z; };
struct T_00c64820 : stub_C_00c64820 { Bf_00c64820 m0; virtual ~T_00c64820(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 16); } };
T_00c64820::~T_00c64820() {}
// as ._ZN10T_00c64820D0Ev 00c64820
