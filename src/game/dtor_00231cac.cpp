#include "wkc2_ref.h"

extern "C" void fn_00032f00(u32);
struct P_00231cac { u32* p; ~P_00231cac() { if (p) { fn_00032f00(*p); p = 0; } } };
struct M_00231cac { ~M_00231cac() __asm__("fn_000330c8"); int x; };
struct D_00231cac { char p[44]; P_00231cac a; M_00231cac b; ~D_00231cac(); };
D_00231cac::~D_00231cac() {}
// as ._ZN10D_00231cacD1Ev 00231cac
