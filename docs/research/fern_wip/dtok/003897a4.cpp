#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" void stub_any();
extern "C" void __attribute__((noinline)) stub_0037ea3c(void* p0) { stub_any(); }
extern "C" void fn_000368d4(void*, int);
struct E { char p[36]; ~E() { fn_000368d4(this, 1); } };
struct D { virtual ~D(); char q[384]; E e[64]; };
D::~D() { stub_0037ea3c(this); }
// as ._ZN1DD0Ev 003897a4
