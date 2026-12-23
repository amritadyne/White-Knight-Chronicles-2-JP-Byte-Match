extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Op_00c7b7ac { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op_00c7b7ac() { clr(); } };
struct stub_C_00c7b7ac { virtual ~stub_C_00c7b7ac(); int z; };
struct L0_00c7b7ac : stub_C_00c7b7ac {  virtual ~L0_00c7b7ac() {} };
struct L1_00c7b7ac : L0_00c7b7ac { int z0[1]; Op_00c7b7ac m0; virtual ~L1_00c7b7ac() {} };
struct T_00c7b7ac : L1_00c7b7ac {  virtual ~T_00c7b7ac(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 16); } };
T_00c7b7ac::~T_00c7b7ac() {}
// as ._ZN10T_00c7b7acD0Ev 00c7b7ac
