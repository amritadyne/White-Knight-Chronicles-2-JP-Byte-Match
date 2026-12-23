extern "C" void stub_any();
#include "wkc2_ref.h"

struct Rt_007db7f8 { virtual ~Rt_007db7f8() {} };
extern "C" void __attribute__((noinline)) stub_007da3fc(void* p0) { stub_any(); }
struct M1_007db7f8 { M1_007db7f8() __asm__("fn_007d6524"); ~M1_007db7f8() __asm__("fn_007d6570"); char p[252]; };
struct M2_007db7f8 { M2_007db7f8() __asm__("fn_007e020c"); ~M2_007db7f8() __asm__("fn_007e2724"); int x; };
struct D_007db7f8 : Rt_007db7f8 { char p[32]; M1_007db7f8 a; M2_007db7f8 b; D_007db7f8(); virtual ~D_007db7f8(); };
D_007db7f8::D_007db7f8() { stub_007da3fc(this); }
// as ._ZN10D_007db7f8C1Ev 007db7f8
