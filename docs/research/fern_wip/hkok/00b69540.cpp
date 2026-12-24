extern "C" void stub_any();
#include "wkc2.h"
struct Rb { int rc; Rb() __asm__("fn_00b2dde8"); virtual void v0(); };
struct Pr { u32 a, b; Pr() : a(0), b(0) {} };
struct Ro : Rb { Pr p; Ro() {} virtual void v0(); };
struct Mi : Ro { Mi() {} virtual void v0(); }; struct De : Mi { int f16; virtual void v0(); De(); };
De::De() { f16 = 0; }
// as ._ZN2DeC1Ev 00b69540
