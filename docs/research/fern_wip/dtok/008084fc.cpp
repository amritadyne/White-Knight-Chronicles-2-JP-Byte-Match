extern "C" void stub_any();
#include "wkc2_ref.h"

struct Rt { virtual ~Rt() {} };
extern "C" void __attribute__((noinline)) stub_00806088(void* p0) { stub_any(); }
struct E { char p[24]; E() __asm__("fn_0080e9a4"); ~E() __asm__("fn_0080e9cc"); };
struct D : Rt { char p[11436]; E e[32]; D(); virtual ~D(); };
D::D() { stub_00806088(this); }
// as ._ZN1DC1Ev 008084fc
