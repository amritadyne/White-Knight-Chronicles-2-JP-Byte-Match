#include "wkc2.h"
struct WW; typedef int LT; 
#define IX(i) i
struct W { char z[404]; void* v; }; struct S;  struct S { char z0[208]; u32 a208; u32 a212; };
 
extern "C" {
int fn_0005a600(WW*, void*, int, int); int fn_0005a71c(WW*, void*, int, int, int); void fn_0004dfc8(WW*, void*, u32, int, bool); void fn_0004fe94(WW*, void*, int, float); u32 fn_00048e64(WW*, int, u32); int fn_0004e7d0(WW*, void*, int); void fn_0004e738(WW*, void*, u32, short);

extern "C" void fn_0071b8f0(S* s, void* v, WW* d) { int v11; LT v13; s->a208 = fn_0005a600(d, v, 100, 320); s->a212 = fn_0005a71c(d, v, 1082, 5, 320); fn_0004dfc8(d, v, 1065, 1, 1); fn_0004dfc8(d, v, 1320, 1, 1); fn_0004fe94(d, v, 1065, 0.0f); fn_0004fe94(d, v, 1320, 0.0f); fn_0004dfc8(d, v, fn_00048e64(d, 102, 320), 1, 1); fn_0004dfc8(d, v, s->a208, 1, 0); v11 = fn_0004e7d0(d, v, 1082); for (v13 = 0; v13 < 5; v13++) { fn_0004e738(d, v, v13 + s->a212, s16((v13 * 44) + v11)); if (v13 != 0) { fn_0004dfc8(d, v, IX(v13) + fn_00048e64(d, 1083, 320), 1, 0); fn_0004dfc8(d, v, v13 + s->a212, 1, 0); fn_0004dfc8(d, v, IX(v13) + fn_00048e64(d, 1072, 320), 1, 0); } else { fn_0004dfc8(d, v, s->a212, 1, 1); fn_0004dfc8(d, v, fn_00048e64(d, 1072, 320), 1, 0); } } fn_0004e738(d, v, 1084, s16(v11 + 56)); fn_0004e738(d, v, 1091, s16(fn_0004e7d0(d, v, 1084) + 56)); fn_0004e738(d, v, 1087, s16(fn_0004e7d0(d, v, 1091) + 332)); fn_0004dfc8(d, v, 1086, 1, 0); fn_0004dfc8(d, v, 1093, 1, 0); fn_0004dfc8(d, v, 1089, 1, 1); fn_0004dfc8(d, v, 1099, 1, 0); fn_0004dfc8(d, v, 1100, 1, 0); fn_0004dfc8(d, v, 1082, 1, 0); fn_0004dfc8(d, v, 1057, 1, 0); }
}
