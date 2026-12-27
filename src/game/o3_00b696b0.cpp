extern "C" void stub_any();
#include "wkc2.h"
struct Rb_00b696b0 { int rc; Rb_00b696b0() __asm__("fn_00b2dde8"); virtual void v0(); };
struct Pr_00b696b0 { u32 a, b; Pr_00b696b0() : a(0), b(0) {} };
struct Ro_00b696b0 : Rb_00b696b0 { Pr_00b696b0 p; Ro_00b696b0() {} virtual void v0(); };
struct Mi_00b696b0 : Ro_00b696b0 { Mi_00b696b0() {} virtual void v0(); }; struct De_00b696b0 : Mi_00b696b0 { int f16; virtual void v0(); De_00b696b0(); };
De_00b696b0::De_00b696b0() { f16 = 0; }
// as ._ZN11De_00b696b0C1Ev 00b696b0
