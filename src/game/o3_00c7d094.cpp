extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Bf_00c7d094 { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf_00c7d094() { clr(); } };
struct stub_C_00c7d094 { virtual ~stub_C_00c7d094(); int z; };
extern "C" { extern void* gv; void fn_00b7b63c(void*, void*); }
struct L0_00c7d094 : stub_C_00c7d094 { Bf_00c7d094 m0; virtual ~L0_00c7d094() {} };
struct L1_00c7d094 : L0_00c7d094 {  virtual ~L1_00c7d094() {} };
struct L2_00c7d094 : L1_00c7d094 {  virtual ~L2_00c7d094() {} };
struct T_00c7d094 : L2_00c7d094 { void* f; virtual ~T_00c7d094(); };
T_00c7d094::~T_00c7d094() { if (f) fn_00b7b63c(gv, f); }
// as ._ZN10T_00c7d094D1Ev 00c7d094
