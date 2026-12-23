extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void fn_000bf800(void*);
extern "C" void fn_000368d4(void*, int);
extern "C" void __attribute__((noinline)) stub_005ca4cc(void* p0) { stub_any(); }
struct Bs_005ccf40 { virtual ~Bs_005ccf40() __asm__("fn_000bf80c"); };
struct M_005ccf40 : Bs_005ccf40 { virtual ~M_005ccf40() { fn_000bf800(this); } char p[1164]; };
struct N_005ccf40 { ~N_005ccf40() { stub_005ca4cc(this); } char x[332]; };
struct O_005ccf40 { ~O_005ccf40() { fn_000368d4(this, 1); } int x; };
struct D_005ccf40 { M_005ccf40 m; N_005ccf40 n; O_005ccf40 o; ~D_005ccf40(); };
D_005ccf40::~D_005ccf40() {}
// as ._ZN10D_005ccf40D1Ev 005ccf40
