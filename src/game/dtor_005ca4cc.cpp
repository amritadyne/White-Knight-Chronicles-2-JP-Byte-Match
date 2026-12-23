#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" void stub_any();
extern "C" void __attribute__((noinline)) stub_005ca4c4(void* p0) { stub_any(); }
struct stub_E_005ca4cc { char p[8]; ~stub_E_005ca4cc() throw() __asm__("stub_005ca4c8"); };
__attribute__((noinline)) stub_E_005ca4cc::~stub_E_005ca4cc() throw() { __asm__(""); }
struct D_005ca4cc { stub_E_005ca4cc e[32]; ~D_005ca4cc(); };
D_005ca4cc::~D_005ca4cc() { stub_005ca4c4(this); }
// as ._ZN10D_005ca4ccD1Ev 005ca4cc
// as ._ZN10D_005ca4ccD2Ev 005ca55c
