extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Bf_00c807d8 { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf_00c807d8() { clr(); } };
struct Op_00c807d8 { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op_00c807d8() { clr(); } };
struct Og_00c807d8 { void* p; void clr() { if (p) { fn_00b2f4a0(p); p = 0; } } ~Og_00c807d8() { clr(); } };
struct stub_C_00c807d8 { virtual ~stub_C_00c807d8(); int z; };
struct L0_00c807d8 : stub_C_00c807d8 { Bf_00c807d8 m0; virtual ~L0_00c807d8() {} };
struct L1_00c807d8 : L0_00c807d8 {  virtual ~L1_00c807d8() {} };
struct T_00c807d8 : L1_00c807d8 { Og_00c807d8 m0; Op_00c807d8 m1; virtual ~T_00c807d8(); };
T_00c807d8::~T_00c807d8() {}
// as ._ZN10T_00c807d8D1Ev 00c807d8
