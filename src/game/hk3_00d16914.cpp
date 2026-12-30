#include "wkc2.h"
struct Em {}; struct Pm { void* d; int n; int h; Pm() __asm__("fn_00cb8350"); ~Pm() __asm__("fn_00cb8e40"); };
struct Ax { void* d; int n; int c; Ax() : d(0), n(0), c(0x80000000) {} }; struct Dw { Ax a; Pm m; Dw() {} }; struct Dv { Dw w; int k; Dv(); };
Dv::Dv() : k(-1) {}
// as ._ZN2DvC2Ev 00d16914
// as ._ZN2DvC1Ev 00d171f0
