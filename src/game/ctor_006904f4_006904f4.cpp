#include "wkc2.h"
extern "C" void stub_any();
extern "C" void __attribute__((noinline)) stub_0068e848(void*) { stub_any(); }
#include "wkc2_ref.h"
struct D_006904f4 { virtual void k(); char p[144]; u32 f148; Ref<2> r; D_006904f4(); };
D_006904f4::D_006904f4() { f148 = 0; stub_0068e848(this); }
