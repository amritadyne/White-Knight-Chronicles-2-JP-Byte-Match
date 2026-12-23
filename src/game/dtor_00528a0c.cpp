#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" void stub_any();
extern "C" void __attribute__((noinline)) stub_00528a04(void* p0) { stub_any(); }
struct stub_E_00528a0c { char p[8]; ~stub_E_00528a0c() throw() __asm__("stub_00528a08"); };
__attribute__((noinline)) stub_E_00528a0c::~stub_E_00528a0c() throw() { __asm__(""); }
struct D_00528a0c { stub_E_00528a0c e[128]; ~D_00528a0c(); };
D_00528a0c::~D_00528a0c() { stub_00528a04(this); }
// as ._ZN10D_00528a0cD1Ev 00528a0c
// as ._ZN10D_00528a0cD2Ev 00528a9c
