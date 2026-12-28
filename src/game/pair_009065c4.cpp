#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S;  struct S { char z0[988]; u16 a988; char z990[4]; bool a994; };
 
extern "C" {
void fn_00bc8110(WW*, void*, u32, int, bool); void fn_00bc86b0(WW*, void*, int, int); void fn_00bc8da0(WW*, void*, int, int, u16);

extern "C" int fn_009065c4(S* s, int a1, W* w) { void* v = w->v; WW* d = (WW*)w; if (s->a994 == 0) { fn_00bc8110(d, v, 122, 1, 0); } fn_00bc8110(d, v, 66, 1, 0); fn_00bc8110(d, v, 128, 1, 0); fn_00bc8110(d, v, 98, 1, 0); fn_00bc86b0(d, v, 114, 0); fn_00bc8da0(d, v, 114, 3, u16(s->a988)); return 1; }
}
