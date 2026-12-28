#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S;  struct S { char z0[36]; u32 a36; char z40[100]; u32 a140; };
 
extern "C" {
int fn_00bcba30(WW*, void*, int); void fn_008fae3c(u32, W*, int, int, float); void fn_00bc8160(WW*, void*, int, float);
static void __attribute__((noinline)) stub_0091dba4(S* p0, W* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" int fn_0091dfb0(S* s, int a1, W* w) { int t1; if (w != 0) { void* v = w->v; WW* d = (WW*)w; stub_0091dba4(s, w); if (s->a140 == 0) { fn_008fae3c(s->a36, w, 277, 1, 1.0f); fn_00bc8160(d, v, 348, 1.0f); s->a140 = 1; } else { if (s->a140 != 1) { if (s->a140 == 2) { s->a140 = 0; } return 3; } t1 = fn_00bcba30(d, v, 277); if ((t1 & 0xff) != 0) { return 2; } s->a140 = 2; } return 2; } return 2; }
}
