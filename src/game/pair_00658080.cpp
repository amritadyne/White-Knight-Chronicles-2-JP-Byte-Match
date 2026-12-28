#include "wkc2.h"
typedef u8 FLT;
struct WW; struct W { char z[404]; void* v; }; struct S;  struct S { char z0[128]; u32 a128; char z132[146]; FLT a278; char z279[5]; u32 a284; };
 
extern "C" {
int fn_0004ff0c(WW*, void*, u32); void fn_000440bc(WW*, void*, u32, int); void fn_00044044(WW*, void*, u32, float);

extern "C" int fn_00658080(S* s, int a1, W* w) { int t0; if (w != 0) { void* v = w->v; WW* d = (WW*)w; if (s->a278 == 0) { if (s->a284 == 0) { fn_000440bc(d, v, s->a128, 0); fn_00044044(d, v, s->a128, 1.0f); fn_00044044(d, v, 142, 1.0f); s->a284 = 2; return 4; } if (s->a284 != 2) { return 4; } t0 = fn_0004ff0c(d, v, s->a128); if ((t0 & 0xff) != 0) { return 4; } return 5; } else { return 5; } } return 4; }
}
