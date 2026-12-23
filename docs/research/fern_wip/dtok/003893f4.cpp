extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void __attribute__((noinline)) stub_0037ea3c(void* p0) { stub_any(); }
extern "C" void fn_000368d4(void*, int);
struct E0 { char p[36]; ~E0() { fn_000368d4(this, 1); } };
struct E : E0 { };
struct D { virtual ~D(); char p[384]; E e[64]; };
D::~D() { stub_0037ea3c(this); }
// as ._ZN1DD1Ev 003893f4
