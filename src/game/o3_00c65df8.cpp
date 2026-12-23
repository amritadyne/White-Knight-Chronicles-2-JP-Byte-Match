extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Bf_00c65df8 { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf_00c65df8() { clr(); } };
struct stub_C_00c65df8 { virtual ~stub_C_00c65df8(); int z; };
struct L0_00c65df8 : stub_C_00c65df8 { Bf_00c65df8 m0; virtual ~L0_00c65df8() {} };
struct L1_00c65df8 : L0_00c65df8 {  virtual ~L1_00c65df8() {} };
struct T_00c65df8 : L1_00c65df8 { Bf_00c65df8 m0; virtual ~T_00c65df8(); };
T_00c65df8::~T_00c65df8() {}
// as ._ZN10T_00c65df8D1Ev 00c65df8
