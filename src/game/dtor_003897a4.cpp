#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" void stub_any();
extern "C" void __attribute__((noinline)) stub_0037ea3c(void* p0) { stub_any(); }
extern "C" void fn_000368d4(void*, int);
struct E_003897a4 { char p[36]; ~E_003897a4() { fn_000368d4(this, 1); } };
struct D_003897a4 { virtual ~D_003897a4(); char q[384]; E_003897a4 e[64]; };
D_003897a4::~D_003897a4() { stub_0037ea3c(this); }
// as ._ZN10D_003897a4D0Ev 003897a4
