extern "C" void stub_any();
#include "wkc2_ref.h"

struct Rt_007db948 { virtual ~Rt_007db948() {} };
extern "C" void __attribute__((noinline)) stub_007da3fc(void* p0) { stub_any(); }
struct M1_007db948 { M1_007db948() __asm__("fn_007d6524"); ~M1_007db948() __asm__("fn_007d6570"); char p[252]; };
struct M2_007db948 { M2_007db948() __asm__("fn_007e020c"); ~M2_007db948() __asm__("fn_007e2724"); int x; };
struct D_007db948 : Rt_007db948 { char p[32]; M1_007db948 a; M2_007db948 b; D_007db948(); virtual ~D_007db948(); };
D_007db948::D_007db948() { stub_007da3fc(this); }
// as ._ZN10D_007db948C1Ev 007db948
