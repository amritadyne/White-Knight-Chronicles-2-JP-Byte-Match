#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
struct M { char p[36]; ~M() __asm__("fn_000330c8"); };
extern "C" void fn_000bf800(void*);
struct Q { ~Q() __asm__("fn_000bf80c"); };
struct N : Q { virtual ~N() { fn_000bf800(this); } char q[124552]; };
struct D { virtual ~D(); int x; N n; M m; };
D::~D() {}
// as ._ZN1DD0Ev 00220c10
// as ._ZN1DD1Ev 00220cd0
// as ._ZN1DD2Ev 00220d84
