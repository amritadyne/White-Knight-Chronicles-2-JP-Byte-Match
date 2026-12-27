extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Bf_00c656dc { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf_00c656dc() { clr(); } };
struct stub_C_00c656dc { virtual ~stub_C_00c656dc(); int z; };
struct L0_00c656dc : stub_C_00c656dc {  virtual ~L0_00c656dc() {} };
struct T_00c656dc : L0_00c656dc { int z0[11]; Bf_00c656dc m0; virtual ~T_00c656dc(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 60); } };
T_00c656dc::~T_00c656dc() {}
// as ._ZN10T_00c656dcD0Ev 00c656dc
