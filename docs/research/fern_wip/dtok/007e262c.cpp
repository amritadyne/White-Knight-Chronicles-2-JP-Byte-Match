#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
struct E1 { char p[1]; ~E1() __asm__("fn_007e2980"); };
struct E2 { char p[88]; ~E2() __asm__("fn_007e291c"); };
struct Bs { virtual ~Bs() {} char q[440]; };
struct D : Bs { E2 a[4]; E1 b[4]; virtual ~D(); };
D::~D() {}
// as ._ZN1DD0Ev 007e262c
// as ._ZN1DD1Ev 007e2724
// as ._ZN1DD2Ev 007e2810
