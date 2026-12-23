#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" void stub_any();
extern "C" void __attribute__((noinline)) stub_005ca4c4(void* p0) { stub_any(); }
struct E { char p[8]; ~E() throw() __asm__("stub_005ca4c8"); };
__attribute__((noinline)) E::~E() throw() { __asm__(""); }
struct D { E e[32]; ~D(); };
D::~D() { stub_005ca4c4(this); }
// as ._ZN1DD1Ev 005ca55c
// as ._ZN1DD2Ev 005ca4cc
