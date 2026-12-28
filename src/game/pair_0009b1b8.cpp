#include "wkc2.h"
struct B_0009b1b8 { u16 a, b; B_0009b1b8() : b(1) {} virtual ~B_0009b1b8() {} virtual void a0(); virtual void a1(); virtual void a2(); }; struct S_0009b1b8 { virtual void s(); }; struct D_0009b1b8 : B_0009b1b8, S_0009b1b8 { vec v; u8 c; u32 d; D_0009b1b8(const vec& x); virtual void s(); };
D_0009b1b8::D_0009b1b8(const vec& x) : v(x), c(0), d(0) {}
