#include "wkc2.h"
extern "C" void stub_any();
extern "C" void __attribute__((noinline)) stub_000d0d9c(void*) { stub_any(); }
#include "wkc2_ref.h"
struct D_000d1508 { char p[176]; Res a, b; char q[4]; Ref<2> c; char r[12]; Ref<2> d; D_000d1508(); };
D_000d1508::D_000d1508() { stub_000d0d9c(this); }
