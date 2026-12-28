#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S; struct S3; struct unk_006eb7d0_a3; struct S { char z0[36]; u32 a36; char z40[80]; u32 a120; char z124[12]; u32 a136; char z140[13]; bool a153; char z154[547]; bool a701; }; struct S3 { char z0[4]; u32 a4; };
struct unk_006eb7d0_a3 { char pad_0[4]; u32 f_4; }; 
extern "C" {
int fn_006b0ec8(u32, int, u32, int); void fn_0004dfc8(WW*, void*, u32, int, bool); void fn_0004fe94(WW*, void*, int, float);

extern "C" int fn_006eb7d0(S* s, int a1, W* w, S3* a3, int a4, int a5) { u8 v0; if (w != 0) { void* he5_ = w->v; if (s->a701 != 0) { void* v = he5_; WW* d = (WW*)w; s->a701 = 0; fn_0004fe94(d, v, 632, 0.0f); fn_006b0ec8(s->a36, s->a136, a3->a4, 3); fn_0004dfc8(d, v, s->a120, 1, 0); return 5; } if (s->a153 == 0) { return 5; } v0 = u8(s->a701); void* v = he5_; WW* d = (WW*)w; fn_006b0ec8(s->a36, s->a136, a3->a4, 3); fn_0004dfc8(d, v, 632, 1, 0); fn_0004dfc8(d, v, s->a120, 1, 0); s->a153 = v0; return 4; } return 4; }
}
