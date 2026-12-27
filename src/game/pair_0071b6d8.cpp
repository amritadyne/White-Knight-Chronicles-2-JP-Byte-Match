#include "wkc2.h"
struct WW; typedef s64 LT; struct W { char z[404]; void* v; }; struct S;  struct S { char z0[208]; u32 a208; char z212[8]; bool a220; char z221[45516]; u8 a45737; };
 
extern "C" {
void fn_0004dfc8(WW*, void*, u32, int, bool); u32 fn_00048e64(WW*, int, u32);
static int __attribute__((noinline)) stub_00718d88(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } static void __attribute__((noinline)) stub_007193bc(S* p0, W* p1, u32 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
extern "C" bool fn_0071b6d8(S* s, int a1, int a2, W* w, void* a4) { u32 t1; int t6; WW* d = (WW*)w; LT v1; void* v = w->v; if (s->a220 != 0) { if (s->a45737 == 0) { return 1; } fn_0004dfc8(d, v, (u32)(s->a208), 1, 0); t1 = (u32)(fn_00048e64(d, 1072, 320)); for (v1 = (int)(0); v1 < 5; ++v1) { fn_0004dfc8(d, v, (u32)((char*)t1 + v1), 1, 0); } fn_0004dfc8(d, v, 1086, 1, 0); fn_0004dfc8(d, v, 1093, 1, 0); fn_0004dfc8(d, v, 1099, 1, 0); t6 = (int)(stub_00718d88(s)); if ((t6 & 0xff) != 0) { fn_0004dfc8(d, v, 1089, 1, 0); fn_0004dfc8(d, v, 1100, 1, 1); } else { fn_0004dfc8(d, v, 1089, 1, 1); fn_0004dfc8(d, v, 1100, 1, 0); } stub_007193bc(s, w, (u32)(a4)); fn_0004dfc8(d, v, 1104, 1, 0); return 1; } return 1;}
}
