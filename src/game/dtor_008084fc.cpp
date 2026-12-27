extern "C" void stub_any();
#include "wkc2_ref.h"

struct Rt_008084fc { virtual ~Rt_008084fc() {} };
extern "C" void __attribute__((noinline)) stub_00806088(void* p0) { stub_any(); }
struct E_008084fc { char p[24]; E_008084fc() __asm__("fn_0080e9a4"); ~E_008084fc() __asm__("fn_0080e9cc"); };
struct D_008084fc : Rt_008084fc { char p[11436]; E_008084fc e[32]; D_008084fc(); virtual ~D_008084fc(); };
D_008084fc::D_008084fc() { stub_00806088(this); }
// as ._ZN10D_008084fcC1Ev 008084fc
