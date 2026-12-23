extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
template <class T_00c77e60> struct Ar_00c77e60 { u32 cap; u32 n; T_00c77e60** d; void clr() { if (d) { for (u32 i = 0; i < n; i++) { T_00c77e60*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } ~Ar_00c77e60() { clr(); } };
struct Bf_00c77e60 { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf_00c77e60() { clr(); } };
struct stub_C_00c77e60 { virtual ~stub_C_00c77e60(); int z; };
struct L0_00c77e60 : stub_C_00c77e60 { Bf_00c77e60 m0; virtual ~L0_00c77e60() {} };
struct L1_00c77e60 : L0_00c77e60 {  virtual ~L1_00c77e60() {} };
struct L2_00c77e60 : L1_00c77e60 { int z0[2]; Ar_00c77e60<void> m0; virtual ~L2_00c77e60() {} };
struct T_00c77e60 : L2_00c77e60 {  virtual ~T_00c77e60(); };
T_00c77e60::~T_00c77e60() {}
// as ._ZN10T_00c77e60D1Ev 00c77e60
