extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); }
template <class T_00c7abf8> struct Ar_00c7abf8 { u32 cap; u32 n; T_00c7abf8** d; void clr() { if (d) { for (u32 i = 0; i < n; i++) { T_00c7abf8*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } ~Ar_00c7abf8() { clr(); } };
struct stub_B_00c7abf8 { int z[2]; virtual ~stub_B_00c7abf8(); };
struct stub_C_00c7abf8 { virtual ~stub_C_00c7abf8(); int z[2]; };
struct M_00c7abf8 : stub_C_00c7abf8 { Ar_00c7abf8<void> a, b; virtual ~M_00c7abf8() {} };
extern "C" void fn_00b2dfdc(void*, u32);
struct T_00c7abf8 : M_00c7abf8 { virtual ~T_00c7abf8(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 36); } };
T_00c7abf8::~T_00c7abf8() {}
// as ._ZN10T_00c7abf8D0Ev 00c7abf8
