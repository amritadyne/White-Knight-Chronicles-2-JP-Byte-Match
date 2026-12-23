extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void fn_000bf800(void*);
extern "C" void fn_000368d4(void*, int);
extern "C" void __attribute__((noinline)) stub_005ca4cc(void* p0) { stub_any(); }
struct Bs { virtual ~Bs() __asm__("fn_000bf80c"); };
struct M : Bs { virtual ~M() { fn_000bf800(this); } char p[1164]; };
struct N { ~N() { stub_005ca4cc(this); } char x[332]; };
struct O { ~O() { fn_000368d4(this, 1); } int x; };
struct D { M m; N n; O o; ~D(); };
D::~D() {}
// as ._ZN1DD1Ev 005cce74
