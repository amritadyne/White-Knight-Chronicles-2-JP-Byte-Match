extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Bf { u32 n; char* p; void clr() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } ~Bf() { clr(); } };
struct Op { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op() { clr(); } };
struct Og { void* p; void clr() { if (p) { fn_00b2f4a0(p); p = 0; } } ~Og() { clr(); } };
struct stub_C { virtual ~stub_C(); int z; };
struct L0 : stub_C { Bf m0; virtual ~L0() {} };
struct L1 : L0 {  virtual ~L1() {} };
struct T : L1 { Og m0; Op m1; virtual ~T(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 28); } };
T::~T() {}
// as ._ZN1TD0Ev 00c80620
