#include "wkc2.h"
struct WW; typedef s64 LT; struct W { char z[404]; void* v; }; struct S;  struct S { char z0[132]; u32 a132; u32 a136; };
 
extern "C" {
int fn_0005a600(WW*, void*, int, int); int fn_0005a71c(WW*, void*, int, int, int); int fn_0004e7d0(WW*, void*, int); void fn_0004e738(WW*, void*, u32, short); u32 fn_00048e64(WW*, int, u32); void fn_0004dfc8(WW*, void*, u32, int, bool); int fn_0004ec5c(WW*, void*, u32, int, u32, int);

extern "C" void fn_0071240c(S* s, void* v, WW* d) { int t2; LT v12; s->a132 = fn_0005a600(d, v, 100, 310); s->a136 = fn_0005a71c(d, v, 810, 7, 310); for (v12 = 0; v12 < 7; v12++) { t2 = fn_0004e7d0(d, v, 810); fn_0004e738(d, v, v12 + s->a136, s16(t2 + v12 * 72)); fn_0004dfc8(d, v, (int)v12 + fn_00048e64(d, 1052, 310), 1, 0); fn_0004dfc8(d, v, v12 + s->a136, 1, 0); fn_0004ec5c(d, v, (int)v12 + fn_00048e64(d, 1050, 310), 0, 268435968, 1); fn_0004ec5c(d, v, (int)v12 + fn_00048e64(d, 1051, 310), 0, 268435968, 1); fn_0004ec5c(d, v, (int)v12 + fn_00048e64(d, 1053, 310), 0, 268435968, 1); fn_0004ec5c(d, v, (int)v12 + fn_00048e64(d, 1054, 310), 0, 268435968, 1); if (v12 == 6) { fn_0004dfc8(d, v, (int)v12 + fn_00048e64(d, 1051, 310), 1, 0); fn_0004dfc8(d, v, (int)v12 + fn_00048e64(d, 1053, 310), 1, 0); fn_0004dfc8(d, v, (int)v12 + fn_00048e64(d, 1054, 310), 1, 0); } } fn_0004dfc8(d, v, fn_00048e64(d, 102, 310), 1, 1); fn_0004dfc8(d, v, s->a132, 1, 0); fn_0004dfc8(d, v, 810, 1, 0); fn_0004dfc8(d, v, 1057, 1, 0); fn_0004dfc8(d, v, 1065, 1, 0); fn_0004dfc8(d, v, 1320, 1, 0); }
}
