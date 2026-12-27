#include "wkc2.h"
struct WW; typedef int LT; struct W { char z[404]; void* v; }; struct S;  struct S { char z0[11348]; u32 a11348; char z11352[76]; u32 a11428; char z11432[808]; u32 a12240; };
 
extern "C" {
int fn_0004e20c(WW*, void*, int, int); void fn_0004e738(WW*, void*, u32, short);
static void __attribute__((noinline)) stub_00805b6c(S* p0) { __asm__ volatile ("" : : "r"(p0)); } static int __attribute__((noinline)) stub_00805bd8(S* p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" void fn_00805c6c(S* s, W* w) { u32 v1; u32 v2; LT v3; u32 v15; if (w != 0) { void* v = w->v; WW* d = (WW*)w; if (s->a11348 == 0) { return; } v1 = s->a11348; stub_00805b6c(s); v2 = s->a12240; s->a11428 = v2 + (s16(fn_0004e20c(d, v, 15, 0))); v15 = v1; for (v3 = 0; v3 < 26; v3++) { fn_0004e738(d, v, v15, s16(stub_00805bd8(s, v3))); v15 = v15 + 1; } return; } }
}
