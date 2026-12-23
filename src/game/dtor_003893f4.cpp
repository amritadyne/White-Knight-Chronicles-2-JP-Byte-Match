extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void __attribute__((noinline)) stub_0037ea3c(void* p0) { stub_any(); }
extern "C" void fn_000368d4(void*, int);
struct E0_003893f4 { char p[36]; ~E0_003893f4() { fn_000368d4(this, 1); } };
struct E_003893f4 : E0_003893f4 { };
struct D_003893f4 { virtual ~D_003893f4(); char p[384]; E_003893f4 e[64]; };
D_003893f4::~D_003893f4() { stub_0037ea3c(this); }
// as ._ZN10D_003893f4D10E_003893f4v 003893f4
