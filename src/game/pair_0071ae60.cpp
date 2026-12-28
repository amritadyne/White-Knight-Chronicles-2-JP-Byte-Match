#include "wkc2.h"
struct WW; typedef s64 LT; struct W { char z[404]; void* v; }; struct S;  struct S { char z0[44]; u32 a44; };
 
extern "C" {
u32 fn_00048e64(WW*, int, u32); void fn_0004dfc8(WW*, void*, u32, int, bool);
static void* __attribute__((noinline)) stub_007182e0(S* p0, W* p1, short p2) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
extern "C" void fn_0071ae60(S* s, W* w, short a2) { u32 t0; u32 t4; u32 v1; LT v2; void* v = w->v; WW* d = (WW*)w; v1 = (u32)(s->a44 + 1000); t0 = (u32)(fn_00048e64((WW*)(v1), 1072, 320)); for (v2 = (int)(0); v2 < 5; v2++) { fn_0004dfc8((WW*)(v1), v, (u32)((char*)t0 + v2), 1, 0); } fn_0004dfc8((WW*)(v1), v, 1086, 1, 0); fn_0004dfc8((WW*)(v1), v, 1093, 1, 0); t4 = (u32)(stub_007182e0(s, w, a2)); if (t4 != 1087) { fn_0004dfc8((WW*)(v1), v, (u32)(t4), 1, 1); } }
}
