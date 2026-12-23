extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
template <class T_00c79450> struct Ar_00c79450 { u32 cap; u32 n; T_00c79450** d; void clr() { if (d) { for (u32 i = 0; i < n; i++) { T_00c79450*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } ~Ar_00c79450() { clr(); } };
struct Op_00c79450 { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op_00c79450() { clr(); } };
struct stub_C_00c79450 { virtual ~stub_C_00c79450(); int z; };
struct L0_00c79450 : stub_C_00c79450 {  virtual ~L0_00c79450() {} };
struct T_00c79450 : L0_00c79450 { Op_00c79450 m0; Ar_00c79450<void> m1; virtual ~T_00c79450(); };
T_00c79450::~T_00c79450() {}
// as ._ZN10T_00c79450D1Ev 00c79450
