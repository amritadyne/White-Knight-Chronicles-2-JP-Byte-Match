#include "wkc2.h"
#define WW W
 typedef int LT; 
#define IX(i) i
struct W { char z[404]; void* v; }; struct S; struct unk_0077eff0_a0_28; struct S { char z0[40]; unk_0077eff0_a0_28* a40; char z44[768]; u32 a812; char z816[48]; bool a864; char z865[96057]; bool a96922; char z96923[47434]; bool a144357; bool a144358; };
struct unk_0077eff0_a0_28 { char pad_0[14716]; u32 f_397c; }; 
extern "C" {
void fn_0004dfc8(WW*, void*, u32, int, bool); u32 fn_00048e64(WW*, int, u32);
static void __attribute__((noinline)) stub_0077ce5c(S* p0, W* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" int fn_0077eff0(S* s, int a1, int a2, W* w) { LT v1; LT v26;  void* v = w->v; WW* d = (WW*)w; s->a96922 = 1; if (s->a864 != 0) { if (s->a144357 == 0) { return 1; } fn_0004dfc8(d, v, s->a812, 1, 0); fn_0004dfc8(d, v, 1816, 1, 0); fn_0004dfc8(d, v, 1830, 1, 0); for (v1 = 0; v1 < 6; v1++) { fn_0004dfc8(d, v, (int)fn_00048e64(d, 1874, 470) + v1, 1, 0); fn_0004dfc8(d, v, fn_00048e64(d, 2074, 470) + IX(v1), 1, 0); fn_0004dfc8(d, v, fn_00048e64(d, 2104, 470) + IX(v1), 1, 0); } for (v26 = 0; v26 < 7; v26++) { fn_0004dfc8(d, v, fn_00048e64(d, 1949, 470) + IX(v26), 1, 0); if (s->a40->f_397c != 10) { fn_0004dfc8(d, v, fn_00048e64(d, 2128, 470) + IX(v26), 1, 0); } } stub_0077ce5c(s, w); if (s->a144358 == 0) { return 1; } if (!(s->a40->f_397c != 7)) { return 4; } } return 1;  }
}
