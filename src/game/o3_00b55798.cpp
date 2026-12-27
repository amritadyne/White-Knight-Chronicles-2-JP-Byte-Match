extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Op_00b55798 { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op_00b55798() { clr(); } };
struct stub_C_00b55798 { virtual ~stub_C_00b55798(); int z; };
struct Gm_00b55798 { int z; void* h; }; extern "C" { extern Gm_00b55798* gm; void fn_00b794cc(void*, void*); }
struct L0_00b55798 : stub_C_00b55798 {  virtual ~L0_00b55798() {} };
struct L1_00b55798 : L0_00b55798 { Op_00b55798 m0; virtual ~L1_00b55798() {} };
struct T_00b55798 : L1_00b55798 { int z0[14]; void* f; virtual ~T_00b55798(); };
T_00b55798::~T_00b55798() { fn_00b794cc(gm->h, f); }
// as ._ZN10T_00b55798D1Ev 00b55798
