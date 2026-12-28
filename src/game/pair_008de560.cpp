#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S; struct unk_008de560_gm5bec; struct S { char z0[116]; u32 a116; u32 a120; bool a124; bool a125; bool a126; };
struct unk_008de560_gm5bec { float f_0; }; extern unk_008de560_gm5bec g_008de560_0;
extern "C" {
void fn_00bc8110(WW*, void*, u32, int, bool); void fn_00bc8680(WW*, void*, int, float); void fn_00bc86e0(WW*, void*, int, float, float, float, int);
static void __attribute__((noinline)) stub_008dddcc(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" int fn_008de560(S* s, int a1, W* w) { s->a116 = 0; s->a120 = 1; s->a125 = 1; s->a126 = 0; void* v = w->v; WW* d = (WW*)w; stub_008dddcc(s); if (s->a124 == 0) { s->a124 = 1; } fn_00bc8110(d, v, 3, 1, 1); fn_00bc8110(d, v, 2, 1, 1); fn_00bc8680(d, v, 2, 0.0f); fn_00bc8110(d, v, 4, 1, 1); fn_00bc86e0(d, v, 4, 0.0f, 1.0f, float(g_008de560_0.f_0), 4); return 3; }
}
