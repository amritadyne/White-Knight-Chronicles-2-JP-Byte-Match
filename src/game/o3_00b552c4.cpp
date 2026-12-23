extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Op_00b552c4 { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op_00b552c4() { clr(); } };
struct stub_C_00b552c4 { virtual ~stub_C_00b552c4(); int z; };
struct Gm_00b552c4 { int z; void* h; }; extern "C" { extern Gm_00b552c4* gm; void fn_00b794cc(void*, void*); }
struct L0_00b552c4 : stub_C_00b552c4 {  virtual ~L0_00b552c4() {} };
struct L1_00b552c4 : L0_00b552c4 { Op_00b552c4 m0; virtual ~L1_00b552c4() {} };
struct T_00b552c4 : L1_00b552c4 { int z0[14]; void* f; virtual ~T_00b552c4(); };
T_00b552c4::~T_00b552c4() { fn_00b794cc(gm->h, f); }
// as ._ZN10T_00b552c4D1Ev 00b552c4
