extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void __attribute__((noinline)) stub_00519448(void* p0) { stub_any(); }
struct Z_0051954c : RefBase { virtual ~Z_0051954c(); };
struct D_0051954c { virtual ~D_0051954c(); RefBase z; };
D_0051954c::~D_0051954c() { stub_00519448(this); }
// as ._ZN10D_0051954cD0Ev 0051954c
