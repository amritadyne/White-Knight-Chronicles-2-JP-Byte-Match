extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); }
template <class T_00c81840> struct Ar_00c81840 { u32 cap; u32 n; T_00c81840** d; void clr() { if (d) { for (u32 i = 0; i < n; i++) { T_00c81840*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } ~Ar_00c81840() { clr(); } };
struct stub_B_00c81840 { int z[2]; virtual ~stub_B_00c81840(); };
struct stub_C_00c81840 { virtual ~stub_C_00c81840(); int z[2]; };
struct M_00c81840 : stub_C_00c81840 { Ar_00c81840<void> a, b; virtual ~M_00c81840() {} };
extern "C" void fn_00b2dfdc(void*, u32);
struct T_00c81840 : M_00c81840 { virtual ~T_00c81840(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 36); } };
T_00c81840::~T_00c81840() {}
// as ._ZN10T_00c81840D0Ev 00c81840
