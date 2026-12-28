#include "wkc2.h"
struct WW; typedef int LT; 
#define IX(i) i
struct W { char z[404]; void* v; }; struct S; struct unk_00748af4_a0_28; struct S { char z0[40]; unk_00748af4_a0_28* a40; char z44[388]; u32 a432; char z436[28]; bool a464; char z465[3384]; u8 a3849; char z3850[42943]; u8 a46793; u8 a46794; char z46795[409]; u32 a47204; };
struct unk_00748af4_a0_28 { char pad_0[14716]; u32 f_397c; }; 
extern "C" {
void fn_0004dfc8(WW*, void*, u32, int, bool); u32 fn_00048e64(WW*, int, u32);
static void __attribute__((noinline)) stub_00748598(S* p0, W* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" int fn_00748af4(S* s, int a1, long a2, W* w) { LT v1; void* v = w->v; WW* d = (WW*)w; s->a3849 = 1; if (s->a464 != 0) { if (s->a46794 == 0) { return 1; } fn_0004dfc8(d, v, s->a432, 1, 0); fn_0004dfc8(d, v, 917, 1, 0); fn_0004dfc8(d, v, 918, 1, 0); for (v1 = 0; v1 < 10; v1++) { fn_0004dfc8(d, v, fn_00048e64(d, 776, 120) + IX(v1), 1, 0); } if (!((s->a47204 & 0x10) != 0)) { fn_0004dfc8(d, v, 1736, 1, 0); } stub_00748598(s, w); if (s->a46793 == 0) { return 1; } if (!(s->a40->f_397c != 7)) { return 4; } } return 1; }
}
