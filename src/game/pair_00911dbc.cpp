// for: 00911dbc
// flags: -O2
//BODY
// game
#include "wkc2.h"
struct WW; typedef int LT; 
#define IX(i) i
struct W { bool z[404]; void* v; }; struct S;  struct S { bool z0[42]; u16 a42; bool z44[172]; u32 a216; };
 
extern "C" {
void fn_00bc8110(WW*, void*, u32, int, bool); s64 fn_00bc8c70(WW*, int, u32);

extern "C" void fn_00911dbc(S* s, W* w) { LT v1; __typeof__(w->v) x_1 = w->v; void* v = x_1; bool v27; WW* d = (WW*)w; for (v1 = 0; v1 != 2; v1++) { v27 = s16(s->a42) == v1; __typeof__(s->a216) x_2 = s->a216; __typeof__(s->a216) x_3 = s->a216; __typeof__(x_3) x_0 = x_2; fn_00bc8110(d, v, fn_00bc8c70(d, 260, x_0) + IX(v1), 1, !v27); (fn_00bc8110(d, v, IX(v1) + fn_00bc8c70(d, 259, s->a216), 1, v27));}}
}
