extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Bf_00c7d21c { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf_00c7d21c() { clr(); } };
struct stub_C_00c7d21c { virtual ~stub_C_00c7d21c(); int z; };
extern "C" { extern void* gv; void fn_00b7b63c(void*, void*); }
struct L0_00c7d21c : stub_C_00c7d21c { Bf_00c7d21c m0; virtual ~L0_00c7d21c() {} };
struct L1_00c7d21c : L0_00c7d21c {  virtual ~L1_00c7d21c() {} };
struct L2_00c7d21c : L1_00c7d21c {  virtual ~L2_00c7d21c() {} };
struct T_00c7d21c : L2_00c7d21c { void* f; virtual ~T_00c7d21c(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 20); } };
T_00c7d21c::~T_00c7d21c() { if (f) fn_00b7b63c(gv, f); }
// as ._ZN10T_00c7d21cD0Ev 00c7d21c
