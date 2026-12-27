extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
template <class T_00af1c10> struct Ar_00af1c10 { u32 cap; u32 n; T_00af1c10** d; void clr() { if (d) { for (u32 i = 0; i < n; i++) { T_00af1c10*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } ~Ar_00af1c10() { clr(); } };
struct Op_00af1c10 { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op_00af1c10() { clr(); } };
struct stub_C_00af1c10 { virtual ~stub_C_00af1c10(); int z; };
struct Vv_00af1c10 { virtual ~Vv_00af1c10(); };
struct L0_00af1c10 : stub_C_00af1c10 { Vv_00af1c10* f; Ar_00af1c10<void> m1; Ar_00af1c10<void> m2; virtual ~L0_00af1c10() {} };
struct T_00af1c10 : L0_00af1c10 { Op_00af1c10 m0; Op_00af1c10 m1; virtual ~T_00af1c10(); };
T_00af1c10::~T_00af1c10() { if (f) delete f; }
// as ._ZN10T_00af1c10D1Ev 00af1c10
