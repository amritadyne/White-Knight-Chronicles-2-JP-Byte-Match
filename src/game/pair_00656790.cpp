#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S; struct unk_00656790_g32d0; struct S { char z0[124]; u32 a124; char z128[72]; u32 a200; };
struct unk_00656790_g32d0 { float f_0; }; extern unk_00656790_g32d0 g_00656790_0;
extern "C" {
void fn_000440bc(WW*, void*, int, int); void fn_00044044(WW*, void*, int, float); void fn_0004fbe4(WW*, void*, u32, float, float, int); void fn_0004dfc8(WW*, void*, u32, int, bool); int fn_00043f44(W*, void*, int);

extern "C" int fn_00656790(S* s, int a1, W* w) { int t5; if (w != 0) { void* v = w->v; WW* d = (WW*)w; if (s->a200 == 1) { fn_000440bc(d, v, 1041, 0); fn_000440bc(d, v, 1068, 0); fn_00044044(d, v, 142, 1.0f); fn_0004fbe4(d, v, s->a124, 0.0f, float(g_00656790_0.f_0 + g_00656790_0.f_0), 1); s->a200 = 2; return 4; } if (s->a200 == 2) { t5 = fn_00043f44(w, v, 1041); if ((t5 & 0xff) != 0) { return 4; } fn_0004dfc8(d, v, 229, 1, 0); s->a200 = 3; } else { if (s->a200 == 3) { s->a200 = 1; fn_0004dfc8(d, v, 195, 1, 0); return 5; } } return 4; } return 1; }
}
