#include "wkc2.h"
typedef bool FLT;
#define WW W
 typedef int LT; 
#define IX(i) i
struct W { char z[404]; void* v; }; struct S; struct unk_0079fc30_a0_24; struct S { char z0[36]; unk_0079fc30_a0_24* a36; char z40[312]; u32 a352; char z356[96097]; FLT a96453; FLT a96454; FLT a96455; u32 a96456; char z96460[47408]; FLT a143868; };
struct unk_0079fc30_a0_24 { char pad_0[14716]; u32 f_397c; }; 
extern "C" {
void fn_0004dfc8(WW*, void*, u32, int, bool); u32 fn_00048e64(WW*, int, u32);
static void __attribute__((noinline)) stub_0079eba0(S* p0, W* p1, u32 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
extern "C" int fn_0079fc30(S* s, int a1, int a2, W* w, void* a4) { u32 v2; LT v3; LT v27; LT v51; LT v75; void* v = w->v; WW* d = (WW*)w; s->a96455 = (u8)(1); if (s->a96453 != 0) { if (s->a96454 == 0) { return 1; } stub_0079eba0(s, w, (u32)(a4)); if (s->a143868 != 0) { if (s->a36->f_397c == 45) { v2 = (u32)(s->a96456 | 0x80); s->a143868 = (u8)(0); s->a96456 = (u32)(v2); return 4; } } fn_0004dfc8(d, v, (u32)(s->a352), 1, 0); for (v3 = (int)(0); v3 < 6; v3++) { fn_0004dfc8(d, v, (u32)(fn_00048e64(d, 2483, 180) + IX(v3)), 1, 0); } for (v27 = (int)(0); v27 < 7; v27++) { fn_0004dfc8(d, v, (u32)(fn_00048e64(d, 2587, 180) + IX(v27)), 1, 0); } fn_0004dfc8(d, v, 2550, 1, 0); fn_0004dfc8(d, v, 2562, 1, 0); fn_0004dfc8(d, v, 2567, 1, 1); fn_0004dfc8(d, v, 2568, 1, 0); fn_0004dfc8(d, v, 2569, 1, 0); return 1; } return 1; }
}
