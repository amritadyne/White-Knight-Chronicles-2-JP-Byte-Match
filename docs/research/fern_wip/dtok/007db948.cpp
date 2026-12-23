extern "C" void stub_any();
#include "wkc2_ref.h"

struct Rt { virtual ~Rt() {} };
extern "C" void __attribute__((noinline)) stub_007da3fc(void* p0) { stub_any(); }
struct M1 { M1() __asm__("fn_007d6524"); ~M1() __asm__("fn_007d6570"); char p[252]; };
struct M2 { M2() __asm__("fn_007e020c"); ~M2() __asm__("fn_007e2724"); int x; };
struct D : Rt { char p[32]; M1 a; M2 b; D(); virtual ~D(); };
D::D() { stub_007da3fc(this); }
// as ._ZN1DC1Ev 007db948
