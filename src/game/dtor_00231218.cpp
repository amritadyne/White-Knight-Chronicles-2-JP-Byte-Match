#include "wkc2_ref.h"

extern "C" void fn_00032f00(u32);
struct P_00231218 { u32* p; ~P_00231218() { if (p) { fn_00032f00(*p); p = 0; } } };
struct M_00231218 { ~M_00231218() __asm__("fn_000330c8"); int x; };
struct D_00231218 { char p[44]; P_00231218 a; M_00231218 b; ~D_00231218(); };
D_00231218::~D_00231218() {}
// as ._ZN10D_00231218D1Ev 00231218
