extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); void fn_00b2f4a0(void*); }
struct Op { void* p; void clr() { if (p) { fn_00b2decc(p); p = 0; } } ~Op() { clr(); } };
struct Of { void* p; int n; void clr() { if (p) { fn_00b2f4a0(p); p = 0; } } ~Of() { clr(); } };
struct stub_C { virtual ~stub_C(); int z; };
struct L0 : stub_C {  virtual ~L0() {} };
struct L1 : L0 {  virtual ~L1() {} };
struct T : L1 { Op m0; Of m1; Op m2; Op m3; virtual ~T(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 28); } };
T::~T() {}
// as ._ZN1TD0Ev 00c6232c
