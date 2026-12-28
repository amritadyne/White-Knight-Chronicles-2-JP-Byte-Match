#include "wkc2.h"
struct WW; typedef bool BT; struct BITS { BT b31 : 1; BT b30 : 1; BT b29 : 1; BT b28 : 1; BT b27 : 1; BT b26 : 1; BT b25 : 1; BT b24 : 1; BT b23 : 1; BT b22 : 1; BT b21 : 1; BT b20 : 1; BT b19 : 1; BT b18 : 1; BT b17 : 1; BT b16 : 1; BT b15 : 1; BT b14 : 1; BT b13 : 1; BT b12 : 1; BT b11 : 1; BT b10 : 1; BT b9 : 1; BT b8 : 1; BT b7 : 1; BT b6 : 1; BT b5 : 1; BT b4 : 1; BT b3 : 1; BT b2 : 1; BT b1 : 1; BT b0 : 1; }; struct W { char z[404]; void* v; }; struct S; struct unk_008004dc_g79bc; struct S { char z0[116]; u32 a116; u32 a120; char z124[60]; u32 a184; char z188[20]; union { u32 a208; BITS b208; }; };
struct unk_008004dc_g79bc { float f_0; }; extern unk_008004dc_g79bc g_008004dc_0;
extern "C" {
void fn_0004fbe4(WW*, void*, u32, float, float, int); int fn_0004ff0c(WW*, void*, u32);

extern "C" int fn_008004dc(S* s, int a1, W* w) { int t1; int t2; int t4; if (w != 0) { void* v = w->v; WW* d = (WW*)w; if (s->b208.b29 != 0) { fn_0004fbe4(d, v, (u32)(275), 0.0f, float(g_008004dc_0.f_0), 4); return 5; } t1 = fn_0004ff0c(d, v, s->a116); if ((t1 & 0xff) == 0) { if (s->a184 == 0) { s->a184 = 4; return 4; } if (s->a184 != 4) { t2 = fn_0004ff0c(d, v, s->a120); if ((t2 & 0xff) == 0) { if (s->a184 == 5) { return 5; } } return 4; } fn_0004fbe4(d, v, (u32)(s->a120), 0.0f, float(g_008004dc_0.f_0), 4); s->a184 = 5; return 4; } else { if (s->a184 != 4) { t4 = fn_0004ff0c(d, v, s->a120); if ((t4 & 0xff) == 0) { if (s->a184 == 5) { return 5; } } return 4; } fn_0004fbe4(d, v, (u32)(s->a120), 0.0f, float(g_008004dc_0.f_0), 4); s->a184 = 5; return 4; } } return 1; }
}
