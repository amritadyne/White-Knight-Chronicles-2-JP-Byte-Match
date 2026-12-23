extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Bf_00c80620 { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf_00c80620() { clr(); } };
struct Op_00c80620 { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op_00c80620() { clr(); } };
struct Og_00c80620 { void* p; void clr() { if (p) { fn_00b2f4a0(p); p = 0; } } ~Og_00c80620() { clr(); } };
struct stub_C_00c80620 { virtual ~stub_C_00c80620(); int z; };
struct L0_00c80620 : stub_C_00c80620 { Bf_00c80620 m0; virtual ~L0_00c80620() {} };
struct L1_00c80620 : L0_00c80620 {  virtual ~L1_00c80620() {} };
struct T_00c80620 : L1_00c80620 { Og_00c80620 m0; Op_00c80620 m1; virtual ~T_00c80620(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 28); } };
T_00c80620::~T_00c80620() {}
// as ._ZN10T_00c80620D0Ev 00c80620
