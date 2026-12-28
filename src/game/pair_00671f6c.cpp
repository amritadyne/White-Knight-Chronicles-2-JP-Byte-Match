#include "wkc2.h"
typedef u8 FLT;
struct WW; typedef int LT; struct W { char z[404]; void* v; }; struct S;  struct S { char z0[148]; u32 a148; u32 a152; u32 a156; u32 a160; u32 a164; char z168[44]; FLT a212; char z213[5]; u16 a218; u16 a220; u16 a222; };
 
extern "C" {
void fn_00053060(WW*, void*, u32);

extern "C" void fn_00671f6c(S* s, W* w) { LT v12; LT v52; LT v92; if (w != 0) { void* v = w->v; WW* d = (WW*)w; if (s->a212 != 0) { for (v12 = 0; v12 < s->a218; v12++) { fn_00053060(d, v, v12 + s->a152); } for (v52 = 0; v52 < s->a220; v52++) { fn_00053060(d, v, v52 + s->a156); } for (v92 = 0; v92 < s->a222; v92++) { fn_00053060(d, v, v92 + s->a160); } fn_00053060(d, v, s->a164); fn_00053060(d, v, s->a148); s->a212 = 0; } } }
}
