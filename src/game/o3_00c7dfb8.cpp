extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Bf_00c7dfb8 { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf_00c7dfb8() { clr(); } };
struct stub_C_00c7dfb8 { virtual ~stub_C_00c7dfb8(); int z; };
extern "C" { extern void* gv; void fn_00b791c8(void*, void*); }
struct L0_00c7dfb8 : stub_C_00c7dfb8 { Bf_00c7dfb8 m0; virtual ~L0_00c7dfb8() {} };
struct L1_00c7dfb8 : L0_00c7dfb8 {  virtual ~L1_00c7dfb8() {} };
struct L2_00c7dfb8 : L1_00c7dfb8 {  virtual ~L2_00c7dfb8() {} };
struct T_00c7dfb8 : L2_00c7dfb8 { void* f; virtual ~T_00c7dfb8(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 20); } };
T_00c7dfb8::~T_00c7dfb8() { if (f) fn_00b791c8(gv, f); }
// as ._ZN10T_00c7dfb8D0Ev 00c7dfb8
