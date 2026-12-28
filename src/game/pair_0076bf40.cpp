#include "wkc2.h"
struct WW; typedef int LT; 
#define IX(i) i
struct W { char z[404]; void* v; }; struct S;  struct S { char z0[50]; u16 a50; char z52[232]; u32 a284; };
 
extern "C" {
void fn_0004dfc8(WW*, void*, u32, int, bool); u32 fn_00048e64(WW*, int, u32); void fn_0004e784(WW*, void*, u32, short);

extern "C" void fn_0076bf40(S* s, W* w) { LT v1; int v28; int v29; void* v = w->v; WW* d = (WW*)w; for (v1 = 0; v1 < 12; v1++) { if ((s16(s->a50)) == v1) { v28 = 0; v29 = 1; } else { v28 = -20; v29 = 0; } fn_0004dfc8(d, v, fn_00048e64(d, 1493, 820) + IX(v1), 1, u8(v29)); fn_0004dfc8(d, v, fn_00048e64(d, 1496, 820) + IX(v1), 1, u8(v29)); fn_0004e784(d, v, s->a284 + v1, s16(v28)); } }
}
