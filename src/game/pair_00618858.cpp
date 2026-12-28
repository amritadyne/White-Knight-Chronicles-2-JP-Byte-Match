#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S; struct unk_00618858_g2a90; struct S { char z0[1148]; u32 a1148; };
struct unk_00618858_g2a90 { float f_0; }; struct unk_00618858_l { union { float v_float; u32 v_u32; } f_0; }; extern unk_00618858_g2a90 g_00618858_0;
extern "C" {
int fn_000438ac(W*, S*); void fn_0004dfc8(WW*, void*, u32, int, bool); void fn_0004fe94(WW*, void*, int, float); void fn_0004fbe4(WW*, void*, int, float, float, int); int fn_0004ff0c(WW*, void*, int);

extern "C" int fn_00618858(S* s, int a1, W* w) { int t0; int t4; unk_00618858_l l; if (w != 0) { void* v = w->v; WW* d = (WW*)w; t0 = fn_000438ac(w, s); if ((t0 & 0xff) != 0) { *(float*)&s->a1148 = 0.0f; fn_0004dfc8(d, v, 985, 1, 1); l.f_0.v_u32 = 0; fn_0004fe94(d, v, 985, float(l.f_0.v_float)); fn_0004fbe4(d, v, 985, 1.0f, float(g_00618858_0.f_0), 1); return 2; } t4 = fn_0004ff0c(d, v, 985); if ((t4 & 0xff) == 0) { return 3; } } return 2; }
}
