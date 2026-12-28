#include "wkc2.h"
typedef u8 FLT;
struct WW; struct W; struct S; struct unk_007f8a94_g7898; struct unk_007f8a94_g7890; struct unk_007f8a94_g788c; struct S { char z0[128]; u32 a128; char z132[344]; u16 a476; u16 a478; u32 a480; char z484[4]; FLT a488; }; struct W { char z0[404]; void* v; char z408[80]; float a488; };
struct unk_007f8a94_g7898 { float f_0; }; struct unk_007f8a94_g7890 { u16 f_0; }; struct unk_007f8a94_g788c { float f_0; }; struct unk_007f8a94_l { u16 f_0; u16 f_2; }; extern unk_007f8a94_g7898 g_007f8a94_0; extern unk_007f8a94_g7890 g_007f8a94_1; extern unk_007f8a94_g788c g_007f8a94_2;
extern "C" {
int fn_0004fff4(WW*, void*, u32); int fn_0004ff0c(WW*, void*, u32); void fn_0004fbe4(WW*, void*, u32, float, float, int); float fn_000450fc(void*, float, short, float); void fn_0004e14c(WW*, void*, int, int, void*, void*); void fn_0004e6c8(WW*, void*, u32, short, short); int fn_00bc3710(float);

extern "C" int fn_007f8a94(S* s, int a1, W* w) { int t0; int t1; float t3; int t8; unk_007f8a94_l l; u32 v1; if (w != 0) { void* v = w->v; WW* d = (WW*)w; if (s->a488 != 0) { return 4; } t0 = fn_0004fff4(d, v, s->a128); if ((t0 & 0xff) == 0) { t3 = fn_000450fc((char*)s + 480, float(g_007f8a94_2.f_0), s16(g_007f8a94_1.f_0), float(w->a488)); fn_0004e14c(d, v, 76, 0, &l, &l.f_2); v1 = s->a128; fn_0004e6c8(d, v, v1, s16(fn_00bc3710(float(float((s16(l.f_0)) + (s16(s->a476))) - t3))), s16(fn_00bc3710(float(float((s16(l.f_2)) + (s16(s->a478))) - t3)))); } else { *(float*)&s->a480 = 0.0f; } t1 = fn_0004ff0c(d, v, s->a128); if ((t1 & 0xff) != 0) { return 3; } fn_0004fbe4(d, v, s->a128, 1.0f, float(g_007f8a94_0.f_0), 1); return 3; } return 3; }
}
