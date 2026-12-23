extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Op_00c7c020 { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op_00c7c020() { clr(); } };
struct stub_C_00c7c020 { virtual ~stub_C_00c7c020(); int z; };
struct L0_00c7c020 : stub_C_00c7c020 {  virtual ~L0_00c7c020() {} };
struct L1_00c7c020 : L0_00c7c020 { int z0[1]; Op_00c7c020 m0; virtual ~L1_00c7c020() {} };
struct T_00c7c020 : L1_00c7c020 {  virtual ~T_00c7c020(); };
T_00c7c020::~T_00c7c020() {}
// as ._ZN10T_00c7c020D1Ev 00c7c020
