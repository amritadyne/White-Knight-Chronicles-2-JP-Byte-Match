extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
template <class T_00c5f998> struct Ar_00c5f998 { u32 cap; u32 n; T_00c5f998** d; void clr() { if (d) { for (u32 i = 0; i < n; i++) { T_00c5f998*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } ~Ar_00c5f998() { clr(); } };
struct stub_C_00c5f998 { virtual ~stub_C_00c5f998(); int z; };
struct T_00c5f998 : stub_C_00c5f998 { int z0[1]; Ar_00c5f998<void> m0; Ar_00c5f998<void> m1; virtual ~T_00c5f998(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 36); } };
T_00c5f998::~T_00c5f998() {}
// as ._ZN10T_00c5f998D0Ev 00c5f998
