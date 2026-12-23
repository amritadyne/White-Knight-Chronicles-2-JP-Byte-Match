#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
struct A1 { char p[4]; ~A1() __asm__("fn_004dfdfc"); };
struct A2 { char p[164]; ~A2() __asm__("fn_004e2f60"); };
struct A3 { char p[992]; ~A3() __asm__("fn_0050bf68"); };
extern "C" void fn_000bf800(void*);
struct Q { ~Q() __asm__("fn_000bf80c"); };
struct N : Q { virtual ~N() { fn_000bf800(this); } char q[280]; };
struct D { virtual ~D(); N n; A3 c; A2 b; A1 a; };
D::~D() {}
// as ._ZN1DD0Ev 0050a58c
// as ._ZN1DD1Ev 0050a6a0
// as ._ZN1DD2Ev 0050a7a0
