extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); }
template <class T_00c5fbc8> struct Ar_00c5fbc8 { u32 cap; u32 n; T_00c5fbc8** d; void clr() { if (d) { for (u32 i = 0; i < n; i++) { T_00c5fbc8*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } ~Ar_00c5fbc8() { clr(); } };
struct stub_B_00c5fbc8 { int z[2]; virtual ~stub_B_00c5fbc8(); };
struct stub_C_00c5fbc8 { virtual ~stub_C_00c5fbc8(); int z[2]; };
struct T_00c5fbc8 : stub_C_00c5fbc8 { Ar_00c5fbc8<void> a, b; virtual ~T_00c5fbc8(); };
T_00c5fbc8::~T_00c5fbc8() {}
// as ._ZN10T_00c5fbc8D1Ev 00c5fbc8
