extern "C" void stub_any();
#include "wkc2.h"
extern "C" void fn_00ae542c(void*);
struct B { virtual void v0(); u32 z[12]; B() __asm__("fn_00ae542c"); };
struct D : B { virtual void v0(); D(); };
inline D::D() {}
D* f() { return new D; }
// as ._Z1fv 00ae81e4
