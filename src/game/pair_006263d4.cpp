#include "wkc2.h"
#define WW W
 typedef int LT; struct W { char z[404]; void* v; }; struct S; struct unk_006263d4_g2c5c; struct unk_006263d4_g2c58; struct S { char z0[42]; u16 a42; char z44[84]; u16 a128; u16 a130; u32 a132; u32 a136; char z140[20]; u32 a160; };
struct unk_006263d4_g2c5c { float f_0; }; struct unk_006263d4_g2c58 { float f_0; }; extern unk_006263d4_g2c5c g_006263d4_0; extern unk_006263d4_g2c58 g_006263d4_1;
extern "C" {
int fn_0004ff0c(WW*, void*, int); void fn_0004e14c(WW*, void*, u32, int, void*, void*); u32 fn_00048e64(WW*, int, u32); void fn_0004e4d4(WW*, void*, u32, short, short); void fn_0004fbe4(WW*, void*, u32, float, float, int); int fn_00050414(WW*, void*, int, int, float, int); void fn_00044168(WW*, void*, int, float);

extern "C" int fn_006263d4(S* s, int a1, W* w) { int t0; float v2; LT v3; int v28; if (w != 0) { void* v = w->v; WW* d = (WW*)w; if (s->a160 != 0) { if (s->a160 == 1) { t0 = fn_0004ff0c(d, v, 391); if ((t0 & 0xff) == 0) { fn_0004e14c(d, v, fn_00048e64(d, 617, 330) + (s16(s->a42)), 0, (char*)s + 128, (char*)s + 130); s->a128 = u16(s->a128 + -40); s->a130 = u16(s->a130 + -24); fn_0004e4d4(d, v, s->a132, s16(s->a128), s16(s->a130)); fn_0004fbe4(d, v, s->a132, 1.0f, float(g_006263d4_0.f_0), 1); return 3; } } return 2; } v2 = float(g_006263d4_1.f_0); fn_0004fbe4(d, v, 391, 1.0f, float(g_006263d4_1.f_0), 4); fn_00050414(d, v, 391, 111, 0.15000000596046448f, 4); for (v3 = 0; v3 < 12; v3++) { fn_0004fbe4(d, v, s->a136 + v3, 1.0f, float(v2), 4); } fn_00044168(d, v, 142, 1.0f); v28 = s16(s->a42); fn_0004fbe4(d, v, 615, 1.0f, float(v2), 4); fn_0004fbe4(d, v, fn_00048e64(d, 392, 330) + v28, 1.0f, float(v2), 4); fn_0004fbe4(d, v, 338, 1.0f, float(v2), 4); s->a160 = 1; return 2; } return 1; }
}
