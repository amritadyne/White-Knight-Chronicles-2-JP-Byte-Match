extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Bf_00c657a4 { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf_00c657a4() { clr(); } };
struct stub_C_00c657a4 { virtual ~stub_C_00c657a4(); int z; };
struct L0_00c657a4 : stub_C_00c657a4 {  virtual ~L0_00c657a4() {} };
struct T_00c657a4 : L0_00c657a4 { int z0[11]; Bf_00c657a4 m0; virtual ~T_00c657a4(); };
T_00c657a4::~T_00c657a4() {}
// as ._ZN10T_00c657a4D1Ev 00c657a4
