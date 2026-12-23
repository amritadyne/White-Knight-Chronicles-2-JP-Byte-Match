extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void __attribute__((noinline)) stub_000c4d54(void* p0) { stub_any(); }
struct D_000c5b64 { int p[2]; int a; Ref<1> r; int b; D_000c5b64(); };
D_000c5b64::D_000c5b64() : a(0), b(0) { stub_000c4d54(this); }
// as ._ZN10D_000c5b64C1Ev 000c5b64
