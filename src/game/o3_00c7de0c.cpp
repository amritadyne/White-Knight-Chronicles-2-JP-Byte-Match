extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Bf_00c7de0c { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf_00c7de0c() { clr(); } };
struct stub_C_00c7de0c { virtual ~stub_C_00c7de0c(); int z; };
extern "C" { extern void* gv; void fn_00b79238(void*, void*); void fn_00b7a1d4(void*, void*); }
struct L0_00c7de0c : stub_C_00c7de0c { Bf_00c7de0c m0; virtual ~L0_00c7de0c() {} };
struct L1_00c7de0c : L0_00c7de0c {  virtual ~L1_00c7de0c() {} };
struct L2_00c7de0c : L1_00c7de0c {  virtual ~L2_00c7de0c() {} };
struct T_00c7de0c : L2_00c7de0c { void* f; void* g; virtual ~T_00c7de0c(); };
T_00c7de0c::~T_00c7de0c() { if (f) fn_00b79238(gv, f); if (g) fn_00b7a1d4(gv, g); }
// as ._ZN10T_00c7de0cD1Ev 00c7de0c
