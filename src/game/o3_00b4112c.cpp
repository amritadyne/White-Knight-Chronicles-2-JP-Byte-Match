extern "C" void stub_any();
#include "wkc2.h"
struct Cb_00b4112c { int x[2]; u32* p; void w(u32 a, u32 b) { p[0] = a; p[1] = b; p += 2; } void w3(u32 a, u32 b, u32 d) { p[0] = a; p[1] = b; p[2] = d; p += 3; }  };
void f_00b4112c(void* t, Cb_00b4112c* c) { c->w(0x41748, 2); c->w(0x41688, 0); c->w(0x41778, 2); c->w(0x416b8, 0); }
// as ._Z10f_00b4112cPvP11Cb_00b4112c 00b4112c
