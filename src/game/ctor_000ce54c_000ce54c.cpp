#include "wkc2.h"
extern "C" void stub_any();
extern "C" void __attribute__((noinline)) stub_000cd5a0(void*) { stub_any(); }
#include "wkc2_ref.h"
struct D_000ce54c { float f0, f4, f8; float f12, f16; char p[132]; Res a, b; char q[16]; Ref<2> c; char z[12]; Ref<2> d; D_000ce54c(); };
D_000ce54c::D_000ce54c() {
f0 = 0;
f4 = 0;
f8 = 0;
f12 = 1;
f16 = 1;
a = Res(); stub_000cd5a0(this); }
