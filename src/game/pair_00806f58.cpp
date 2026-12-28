#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S; struct unk_00806f58_g7aa8; struct S { char z0[112]; u32 a112; char z116[6280]; u16 a6396; u16 a6398; };
struct unk_00806f58_g7aa8 { float f_0; }; extern unk_00806f58_g7aa8 g_00806f58_0;
extern "C" {
int fn_000438ac(W*, S*); int fn_0004fff4(WW*, void*, int); u32 fn_00048e64(WW*, int, u32); int fn_0004e248(WW*, void*, u32, int); int fn_0004e20c(WW*, void*, u32, int); void fn_0004e4d4(WW*, void*, u32, short, short); int fn_0004fbe4(WW*, void*, u32, float, float, int); void fn_000501c4(WW*, void*, int, int, float, int);

extern "C" int fn_00806f58(S* s, int a1, W* w) { int t0; int t1; u32 t2; int t4; int v2; if (w != 0) { void* v = w->v; WW* d = (WW*)w; t0 = fn_000438ac(w, s); if ((t0 & 0xff) != 0) { fn_000501c4(d, v, 33, 377, 0.15000000596046448f, 1); fn_0004fbe4(d, v, 33, 1.0f, 0.15000000596046448f, 1); return 2; } t1 = fn_0004fff4(d, v, 33); if ((t1 & 0xff) == 0) { t2 = fn_00048e64(d, 48, 900); s->a6396 = fn_0004e248(d, v, t2, 0); t4 = fn_0004e20c(d, v, t2, 0); s->a6398 = t4; fn_0004e4d4(d, v, s->a112, s16(s->a6396 + -38), s16(t4 + -28)); fn_0004fbe4(d, v, s->a112, 1.0f, float(g_00806f58_0.f_0 + g_00806f58_0.f_0), 1); v2 = 3; } else { v2 = 2; } return v2; } return 1; }
}
