#include "wkc2.h"
struct WW; typedef int LT; struct W { char z[404]; void* v; }; struct S; struct unk_00738588_a0_49c; struct S { char z0[36]; u32 a36; char z40[1140]; unk_00738588_a0_49c* a1180; char z1184[392]; u32 a1576; u32 a1580; u32 a1584; u32 a1588; char z1592[29]; u8 a1621; char z1622[425]; u8 a2047; char z2048[657]; u8 a2705; };
struct unk_00738588_a0_49c { char pad_0[12922]; u8 f_327a; char pad_327b[1801]; u32 f_3984; }; 
extern "C" {
void fn_0004dfc8(WW*, void*, u32, int, bool); void fn_006ad34c(u32, W*, int); void fn_006abd70(u32, int); void fn_006e71d8(u32, W*); void fn_006accc4(u32);

extern "C" int fn_00738588(S* s, int a1, W* w) { LT v1; LT v25; LT v50; unk_00738588_a0_49c* v74; void* v = w->v; WW* d = (WW*)w; fn_0004dfc8(d, v, 238, 1, 0); s->a1621 = (u8)(0); s->a2047 = (u8)(0); for (v1 = (int)(0); v1 < 5; v1++) { fn_0004dfc8(d, v, (u32)(s->a1576 + v1), 1, 0); } for (v25 = (int)(0); v25 < 3; v25++) { fn_0004dfc8(d, v, (u32)(s->a1580 + v25), 1, 0); fn_0004dfc8(d, v, (u32)(s->a1584 + v25), 1, 0); } for (v50 = (int)(0); v50 < 2; v50++) { fn_0004dfc8(d, v, (u32)(s->a1588 + v50), 1, 0); } if (s->a2705 != 0) { if (!(s->a1180->f_327a != 0)) { v74 = (unk_00738588_a0_49c*)(s->a1180); v74->f_327a = 1; fn_006accc4((u32)(v74)); } fn_006ad34c((u32)(s->a1180), w, (int)(s->a1180->f_3984)); fn_006abd70((u32)(s->a1180), 0); fn_006e71d8((u32)(s->a36), w); return 0; } return 1; }
}
