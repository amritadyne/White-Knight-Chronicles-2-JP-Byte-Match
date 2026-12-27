extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Op_00b55688 { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op_00b55688() { clr(); } };
struct stub_C_00b55688 { virtual ~stub_C_00b55688(); int z; };
struct Gm_00b55688 { int z; void* h; }; extern "C" { extern Gm_00b55688* gm; void fn_00b794cc(void*, void*); }
struct L0_00b55688 : stub_C_00b55688 {  virtual ~L0_00b55688() {} };
struct L1_00b55688 : L0_00b55688 { Op_00b55688 m0; virtual ~L1_00b55688() {} };
struct T_00b55688 : L1_00b55688 { int z0[14]; void* f; virtual ~T_00b55688(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 72); } };
T_00b55688::~T_00b55688() { fn_00b794cc(gm->h, f); }
// as ._ZN10T_00b55688D0Ev 00b55688
