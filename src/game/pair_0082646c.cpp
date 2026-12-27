#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S;  struct S { char z0[44]; u32 a44; char z48[6576]; u32 a6624; };
 
extern "C" {
int fn_00bc8140(u32, int); int fn_00bc8150(WW*, void*, int); void fn_00bc8110(WW*, void*, u32, int, bool); void fn_00bc8160(WW*, void*, int, float); void fn_00bc8170(WW*, void*, int, u32);

extern "C" int fn_0082646c(S* s, int a1, W* w) { int t0; int t1; int v2; int v4; if (w != 0) { void* v = w->v; WW* d = (WW*)w; t0 = fn_00bc8140(s->a44, 1); if ((t0 & 0xff) != 0) { if (s->a6624 == 0) { fn_00bc8110(d, v, 63, 1, 1); fn_00bc8160(d, v, 63, 1.0f); fn_00bc8110(d, v, 66, 1, 1); fn_00bc8170(d, v, 66, s->a44 + 4655); s->a6624 = 1; return 2; } if (s->a6624 == 1) { t1 = fn_00bc8150(d, v, 63); if ((t1 & 0xff) == 0) { s->a6624 = 2; v2 = 3; } else { v2 = 2; } v4 = v2; } else { v4 = 3; } return v4; } } return 2; }
}
