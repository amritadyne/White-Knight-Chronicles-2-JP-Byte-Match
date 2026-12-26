#include "wkc2.h"
#include "wkc2_ref.h"
extern "C" void stub_any();
extern "C" void __attribute__((noinline)) stub_000c617c(void*, const Ref<1>&) { stub_any(); }
struct D_000c72a0 { u32 f0, f4, f8; Ref<1> r; u32 f16; D_000c72a0(const Ref<1>& a); };
D_000c72a0::D_000c72a0(const Ref<1>& a) : f8(0), r(), f16(0) { stub_000c617c(this, Ref<1>(a)); }
