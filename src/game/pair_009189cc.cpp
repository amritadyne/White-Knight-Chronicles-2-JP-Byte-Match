#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S; struct unk_009189cc_gm4fa0; struct S { char z0[36]; u32 a36; char z40[100]; u32 a140; u32 a144; };
struct unk_009189cc_gm4fa0 { float f_0; }; extern unk_009189cc_gm4fa0 g_009189cc_0;
extern "C" {
int fn_008f6db8(u32); int fn_00bcba30(WW*, void*, int); void fn_00bc95c0(WW*, void*, int); void fn_00bc8640(WW*, void*, int, float, float, int);

extern "C" int fn_009189cc(S* s, int a1, W* w) { int t0; int t1; if (w != 0) { void* v = w->v; WW* d = (WW*)w; if (s->a140 != 0) { if (s->a140 != 1) { if (s->a140 != 2) { return 3; } s->a140 = 0; t0 = fn_008f6db8(s->a36); if ((t0 & 0xff) == 0) { return 3; } s->a144 = s->a144 | 0x8; return 4; } t1 = fn_00bcba30(d, v, 227); if ((t1 & 0xff) != 0) { return 2; } s->a140 = 2; return 2; } s->a140 = 1; fn_00bc95c0(d, v, 227); fn_00bc8640(d, v, 227, 1.0f, float(g_009189cc_0.f_0), 4); return 2; } return 2; }
}
