extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Op_00c7c8f8 { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op_00c7c8f8() { clr(); } };
struct stub_C_00c7c8f8 { virtual ~stub_C_00c7c8f8(); int z; };
struct L0_00c7c8f8 : stub_C_00c7c8f8 {  virtual ~L0_00c7c8f8() {} };
struct L1_00c7c8f8 : L0_00c7c8f8 {  virtual ~L1_00c7c8f8() {} };
struct L2_00c7c8f8 : L1_00c7c8f8 { int z0[2]; Op_00c7c8f8 m0; virtual ~L2_00c7c8f8() {} };
struct T_00c7c8f8 : L2_00c7c8f8 {  virtual ~T_00c7c8f8(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 24); } };
T_00c7c8f8::~T_00c7c8f8() {}
// as ._ZN10T_00c7c8f8D0Ev 00c7c8f8
