extern "C" void stub_any();
#include "wkc2.h"
struct Rb_00b69540 { int rc; Rb_00b69540() __asm__("fn_00b2dde8"); virtual void v0(); };
struct Pr_00b69540 { u32 a, b; Pr_00b69540() : a(0), b(0) {} };
struct Ro_00b69540 : Rb_00b69540 { Pr_00b69540 p; Ro_00b69540() {} virtual void v0(); };
struct Mi_00b69540 : Ro_00b69540 { Mi_00b69540() {} virtual void v0(); }; struct De_00b69540 : Mi_00b69540 { int f16; virtual void v0(); De_00b69540(); };
De_00b69540::De_00b69540() { f16 = 0; }
// as ._ZN11De_00b69540C1Ev 00b69540
