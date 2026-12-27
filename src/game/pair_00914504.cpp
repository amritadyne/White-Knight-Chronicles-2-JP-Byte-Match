#include "wkc2.h"
typedef bool FLT;
struct WW; struct W { char z[404]; void* v; }; struct S;  struct S { char z0[272]; u32 a272; u32 a276; u32 a280; u32 a284; u32 a288; u32 a292; FLT a296; char z297[3]; u32 a300; };
 
extern "C" {
int fn_00bc8dd0(WW*, void*, int, int); int fn_00bc8a00(WW*, void*, int, int, int); void fn_00bc8110(WW*, void*, u32, int, bool);

extern "C" void fn_00914504(S* s, W* w) { void* v = w->v; WW* d = (WW*)w; if (s->a296 == 0) { s->a272 = fn_00bc8dd0(d, v, 30, s->a300); s->a276 = fn_00bc8a00(d, v, 150, 10, s->a300); s->a280 = fn_00bc8a00(d, v, 168, 2, s->a300); s->a284 = fn_00bc8a00(d, v, 176, 3, s->a300); s->a288 = fn_00bc8a00(d, v, 184, 2, s->a300); s->a292 = fn_00bc8a00(d, v, 200, 10, s->a300); s->a296 = 1; fn_00bc8110(d, v, s->a272, 1, 0); } }
}
