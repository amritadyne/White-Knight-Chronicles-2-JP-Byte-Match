extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void __attribute__((noinline)) stub_000c4d54(void* p0) { stub_any(); }
struct D { int p[2]; int a; Ref<1> r; int b; D(); };
D::D() : a(0), b(0) { stub_000c4d54(this); }
// as ._ZN1DC1Ev 000c7484
