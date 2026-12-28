#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S; struct unk_00681624_a0_24; struct S { char z0[36]; unk_00681624_a0_24* a36; char z40[116]; u32 a156; };
struct unk_00681624_a0_24 { char pad_0[4520]; float f_11a8; float f_11ac; }; 
extern "C" {
void fn_000501c4(WW*, void*, u32, int, float, int); void fn_0004fbe4(WW*, void*, u32, float, float, int);

extern "C" void fn_00681624(S* s, W* w) { float v1; float v2; if (w != 0) { void* v = w->v; WW* d = (WW*)w; v1 = float(s->a36->f_11ac); v2 = float(s->a36->f_11a8 + s->a36->f_11a8); fn_000501c4(d, v, (u32)(1244), -100, float(s->a36->f_11a8 + s->a36->f_11a8), 4); fn_0004fbe4(d, v, (u32)(1244), 0.0f, float(v1), 8); fn_000501c4(d, v, (u32)(s->a156), -69, float(v2), 4); fn_0004fbe4(d, v, (u32)(s->a156), 0.0f, float(v1), 8); } }
}
