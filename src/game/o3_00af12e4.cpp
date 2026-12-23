extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
template <class T_00af12e4> struct Ar_00af12e4 { u32 cap; u32 n; T_00af12e4** d; void clr() { if (d) { for (u32 i = 0; i < n; i++) { T_00af12e4*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } ~Ar_00af12e4() { clr(); } };
struct Op_00af12e4 { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op_00af12e4() { clr(); } };
struct stub_C_00af12e4 { virtual ~stub_C_00af12e4(); int z; };
struct Vv_00af12e4 { virtual ~Vv_00af12e4(); };
struct L0_00af12e4 : stub_C_00af12e4 { Vv_00af12e4* f; Ar_00af12e4<void> m1; Ar_00af12e4<void> m2; virtual ~L0_00af12e4() {} };
struct T_00af12e4 : L0_00af12e4 { Op_00af12e4 m0; Op_00af12e4 m1; virtual ~T_00af12e4(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 52); } };
T_00af12e4::~T_00af12e4() { if (f) delete f; }
// as ._ZN10T_00af12e4D0Ev 00af12e4
