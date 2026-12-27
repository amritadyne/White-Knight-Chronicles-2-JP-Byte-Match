#include "wkc2.h"
struct WW; typedef int LT; 
#define IX(i) i
struct W { char z[404]; void* v; }; struct S;  struct S { char z0[356]; u32 a356; u32 a360; };
 
extern "C" {
int fn_0005a600(WW*, void*, int, int); int fn_0005a71c(WW*, void*, int, int, int); void fn_0004dfc8(WW*, void*, u32, int, bool); s64 fn_00048e64(WW*, int, u32); int fn_0004fe94(WW*, void*, int, float); void fn_0004e738(WW*, void*, u32, short);

extern "C" void fn_0070d5bc(S* s, void* v, WW* d) { LT v0; s->a356 = (u32)(fn_0005a600(d, v, 100, 350)); s->a360 = (u32)(fn_0005a71c(d, v, 1135, 10, 350)); fn_0004dfc8(d, v, 1128, 1, 1); fn_0004dfc8(d, v, (u32)(fn_00048e64(d, 102, 350)), 1, 1); fn_0004dfc8(d, v, (u32)(s->a356), 1, 0); fn_0004fe94(d, v, 1128, 0.0f); for (v0 = (int)(0); v0 < 10; v0++) { fn_0004e738(d, v, (u32)((char*)s->a360 + v0), s16(v0 << 5)); fn_0004dfc8(d, v, (u32)(fn_00048e64(d, 1136, 350) + IX(v0)), 1, 0); } fn_0004dfc8(d, v, 1135, 1, 0); }
}
