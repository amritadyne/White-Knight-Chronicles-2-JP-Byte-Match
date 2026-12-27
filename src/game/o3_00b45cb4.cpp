extern "C" void stub_any();
#include "wkc2.h"
struct Cb_00b45cb4 { int x[2]; u32* p; void w(u32 a, u32 b) { p[0] = a; p[1] = b; p += 2; } void w3(u32 a, u32 b, u32 d) { p[0] = a; p[1] = b; p[2] = d; p += 3; }  };
union Hv_00b45cb4 { int v; u16 s; u8 b[4]; };
struct T_00b45cb4 { int x[15]; Hv_00b45cb4 v; };
void f_00b45cb4(T_00b45cb4* t, Cb_00b45cb4* c, Hv_00b45cb4* k) { if (t->v.v == k->v) return; t->v.v = k->v; c->w(0x4031c, k->v); c->w(0x4037c, 0); }
// as ._Z10f_00b45cb4P10T_00b45cb4P11Cb_00b45cb4P11Hv_00b45cb4 00b45cb4
