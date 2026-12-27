extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Op_00c624e0 { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op_00c624e0() { clr(); } };
struct Of_00c624e0 { void* p; int n; void clr() { if (p) { fn_00b2f4a0(p); p = 0; } } ~Of_00c624e0() { clr(); } };
struct stub_C_00c624e0 { virtual ~stub_C_00c624e0(); int z; };
struct L0_00c624e0 : stub_C_00c624e0 {  virtual ~L0_00c624e0() {} };
struct L1_00c624e0 : L0_00c624e0 {  virtual ~L1_00c624e0() {} };
struct T_00c624e0 : L1_00c624e0 { Op_00c624e0 m0; Of_00c624e0 m1; Op_00c624e0 m2; Op_00c624e0 m3; virtual ~T_00c624e0(); };
T_00c624e0::~T_00c624e0() {}
// as ._ZN10T_00c624e0D1Ev 00c624e0
