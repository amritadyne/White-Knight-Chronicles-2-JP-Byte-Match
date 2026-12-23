extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void __attribute__((noinline)) stub_00519448(void* p0) { stub_any(); }
struct Z : RefBase { virtual ~Z(); };
struct D { virtual ~D(); RefBase z; };
D::~D() { stub_00519448(this); }
// as ._ZN1DD0Ev 0051954c
