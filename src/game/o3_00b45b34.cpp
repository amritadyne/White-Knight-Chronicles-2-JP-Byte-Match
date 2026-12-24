extern "C" void stub_any();
#include "wkc2.h"
struct Cb_00b45b34 { int x[2]; u32* p; void w(u32 a, u32 b) { p[0] = a; p[1] = b; p += 2; } void w3(u32 a, u32 b, u32 d) { p[0] = a; p[1] = b; p[2] = d; p += 3; }  };
union Hv_00b45b34 { int v; u16 s; u8 b[4]; };
union Hs_00b45b34 { u16 s; u8 b[2]; }; struct T_00b45b34 { char x[48]; Hs_00b45b34 v; };
void f_00b45b34(T_00b45b34* t, Cb_00b45b34* c, Hv_00b45b34* k) { if (t->v.s == k->s) return; t->v.s = k->s; c->w3(0x80308, k->b[0] | 512, k->b[1]); }
// as ._Z10f_00b45b34P10T_00b45b34P11Cb_00b45b34P11Hv_00b45b34 00b45b34
