#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" void stub_any();
extern "C" void __attribute__((noinline)) stub_00528a04(void* p0) { stub_any(); }
struct E { char p[8]; ~E() throw() __asm__("stub_00528a08"); };
__attribute__((noinline)) E::~E() throw() { __asm__(""); }
struct D { E e[128]; ~D(); };
D::~D() { stub_00528a04(this); }
// as ._ZN1DD1Ev 00528a0c
// as ._ZN1DD2Ev 00528a9c
