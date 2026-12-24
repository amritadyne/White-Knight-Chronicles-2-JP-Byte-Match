extern "C" void stub_any();
#include "wkc2.h"
struct Cb_00b45998 { int x[2]; u32* p; void w(u32 x, u32 y) { ((u32*)p)[0] = x; ((u32*)p)[1] = y; p += 2; } }; struct T_00b45998 { int x[7]; u32 v; };
void f_00b45998(T_00b45998* t, Cb_00b45998* c, u32 v) { if (t->v == v) return; t->v = v; u32 r = v >> 3 & 1; if (v & 4) r |= 0x100; if (v & 2) r |= 0x10000; if (v & 1) r |= 0x1000000; c->w(0x40324, r); }
// as ._Z10f_00b45998P10T_00b45998P11Cb_00b45998j 00b45998
