#include "wkc2_ref.h"

extern "C" void fn_00032f00(u32);
struct P { u32* p; ~P() { if (p) { fn_00032f00(*p); p = 0; } } };
struct M { ~M() __asm__("fn_000330c8"); int x; };
struct D { char p[44]; P a; M b; ~D(); };
D::~D() {}
// as ._ZN1DD1Ev 00231218
