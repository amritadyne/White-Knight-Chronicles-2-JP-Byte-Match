extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void __attribute__((noinline)) stub_0037ea3c(void* p0) { stub_any(); }
extern "C" void fn_000368d4(void*, int);
struct E0_00389864 { char p[36]; ~E0_00389864() { fn_000368d4(this, 1); } };
struct E_00389864 : E0_00389864 { };
struct D_00389864 { virtual ~D_00389864(); char p[384]; E_00389864 e[64]; };
D_00389864::~D_00389864() { stub_0037ea3c(this); }
// as ._ZN10D_00389864D10E_00389864v 00389864
