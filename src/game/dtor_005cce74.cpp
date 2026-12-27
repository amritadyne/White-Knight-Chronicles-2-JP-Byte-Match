extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void fn_000bf800(void*);
extern "C" void fn_000368d4(void*, int);
extern "C" void __attribute__((noinline)) stub_005ca4cc(void* p0) { stub_any(); }
struct Bs_005cce74 { virtual ~Bs_005cce74() __asm__("fn_000bf80c"); };
struct M_005cce74 : Bs_005cce74 { virtual ~M_005cce74() { fn_000bf800(this); } char p[1164]; };
struct N_005cce74 { ~N_005cce74() { stub_005ca4cc(this); } char x[332]; };
struct O_005cce74 { ~O_005cce74() { fn_000368d4(this, 1); } int x; };
struct D_005cce74 { M_005cce74 m; N_005cce74 n; O_005cce74 o; ~D_005cce74(); };
D_005cce74::~D_005cce74() {}
// as ._ZN10D_005cce74D1Ev 005cce74
