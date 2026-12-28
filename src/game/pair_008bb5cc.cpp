#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S;  struct S { char z0[184]; u32 a184; };
 
extern "C" {
int fn_00bc8150(WW*, void*, int); void fn_00bc8110(WW*, void*, u32, int, bool); void fn_00bc8640(WW*, void*, int, float, float, int);

extern "C" int fn_008bb5cc(S* s, float f0, W* w, int a3, int a4) { int t0; if (w != 0) { void* v = w->v; WW* d = (WW*)w; if (s->a184 == 0) { fn_00bc8640(d, v, 11, 0.0f, 0.05000000074505806f, 1); s->a184 = 4; } else { if (s->a184 == 4) { t0 = fn_00bc8150(d, v, 11); if ((t0 & 0xff) == 0) { fn_00bc8110(d, v, 11, 1, 0); return 5; } } } return 4; } return 1; }
}
