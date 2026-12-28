#include "wkc2.h"
struct WW; typedef int LT; struct W { char z[404]; void* v; }; struct S;  struct S { char z0[284]; u32 a284; u32 a288; u32 a292; char z296[59]; u8 a355; };
 
extern "C" {
void fn_0004dfc8(WW*, void*, u32, int, bool); int fn_0004e784(WW*, void*, int, int);

extern "C" int fn_0076d21c(S* s, int a1, W* w) { LT v1; LT v25; LT v49; int v73; if (w != 0) { void* v = w->v; WW* d = (WW*)w; fn_0004dfc8(d, v, 1607, 1, 0); fn_0004e784(d, v, 1607, 0); for (v1 = 0; v1 < 12; v1++) { fn_0004dfc8(d, v, s->a284 + v1, 1, 0); } for (v25 = 0; v25 < 10; v25++) { fn_0004dfc8(d, v, s->a288 + v25, 1, 0); } for (v49 = 0; v49 < 2; v49++) { fn_0004dfc8(d, v, s->a292 + v49, 1, 0); } s->a355 = 0; v73 = 1; } else { v73 = 5; } return v73; }
}
