#include "wkc2.h"
typedef u8 FLT;
struct WW; struct W { char z[404]; void* v; }; struct S; struct unk_00647998_g3148; struct S { char z0[42]; u16 a42; char z44[72]; u32 a116; char z120[31]; FLT a151; };
struct unk_00647998_g3148 { float f_0; }; struct unk_00647998_l { u16 f_0; u16 f_2; }; extern unk_00647998_g3148 g_00647998_0;
extern "C" {
int fn_0004ff0c(WW*, void*, u32); u32 fn_00048e64(WW*, int, u32); void fn_0004e14c(WW*, void*, u32, int, void*, void*); void fn_0004517c(WW*, void*, u32, void*, void*, void*, float); void fn_0004fbe4(WW*, void*, u32, float, float, int);

extern "C" int fn_00647998(S* s, int a1, W* w) { int t1; int t5; unk_00647998_l l; if (w != 0) { void* v = w->v; WW* d = (WW*)w; if (s->a151 != 0) { t1 = fn_0004ff0c(d, v, fn_00048e64(d, 253, 1360) + (s16(s->a42))); if ((t1 & 0xff) == 0) { return 4; } } else { fn_0004e14c(d, v, fn_00048e64(d, 253, 1360) + (s16(s->a42)), 0, &l, &l.f_2); l.f_0 = u16(l.f_0 + -42); l.f_2 = u16(l.f_2 + -21); fn_0004517c(d, v, s->a116, (char*)s + 136, &l, &l.f_2, 1.0f); t5 = fn_0004ff0c(d, v, s->a116); if ((t5 & 0xff) != 0) { return 3; } fn_0004fbe4(d, v, s->a116, 1.0f, float(g_00647998_0.f_0 + g_00647998_0.f_0), 1); return 3; } } return 3; }
}
