#include "wkc2.h"
extern "C" void stub_any();


struct Rt_00808608 { virtual ~Rt_00808608() {} };
extern "C" void __attribute__((noinline)) stub_00806088(void* p0) { stub_any(); }
struct E_00808608 { char p[24]; E_00808608() __asm__("fn_0080e9a4"); ~E_00808608() __asm__("fn_0080e9cc"); };
struct D_00808608 : Rt_00808608 { char p[11436]; E_00808608 e[32]; D_00808608(); virtual ~D_00808608(); };
D_00808608::D_00808608() { stub_00806088(this); }

