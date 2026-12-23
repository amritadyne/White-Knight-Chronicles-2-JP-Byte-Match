extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Op_00c6232c { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op_00c6232c() { clr(); } };
struct Of_00c6232c { void* p; int n; void clr() { if (p) { fn_00b2f4a0(p); p = 0; } } ~Of_00c6232c() { clr(); } };
struct stub_C_00c6232c { virtual ~stub_C_00c6232c(); int z; };
struct L0_00c6232c : stub_C_00c6232c {  virtual ~L0_00c6232c() {} };
struct L1_00c6232c : L0_00c6232c {  virtual ~L1_00c6232c() {} };
struct T_00c6232c : L1_00c6232c { Op_00c6232c m0; Of_00c6232c m1; Op_00c6232c m2; Op_00c6232c m3; virtual ~T_00c6232c(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 28); } };
T_00c6232c::~T_00c6232c() {}
// as ._ZN10T_00c6232cD0Ev 00c6232c
