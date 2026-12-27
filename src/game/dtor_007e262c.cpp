#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
struct E1_007e262c { char p[1]; ~E1_007e262c() __asm__("fn_007e2980"); };
struct E2_007e262c { char p[88]; ~E2_007e262c() __asm__("fn_007e291c"); };
struct Bs_007e262c { virtual ~Bs_007e262c() {} char q[440]; };
struct D_007e262c : Bs_007e262c { E2_007e262c a[4]; E1_007e262c b[4]; virtual ~D_007e262c(); };
D_007e262c::~D_007e262c() {}
// as ._ZN10D_007e262cD0Ev 007e262c
// as ._ZN10D_007e262cD1Ev 007e2724
// as ._ZN10D_007e262cD2Ev 007e2810
