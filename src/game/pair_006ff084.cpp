#include "wkc2.h"
struct WW; typedef int LT; struct W { char z[404]; void* v; }; struct S; struct unk_006ff084_a0_6c8; struct S { char z0[1736]; unk_006ff084_a0_6c8* a1736; char z1740[312]; u32 a2052; char z2056[4]; u32 a2060; u32 a2064; char z2068[60]; u32 a2128; };
struct unk_006ff084_a0_6c8 { char pad_0[14716]; u32 f_397c; }; 
extern "C" {
void fn_006ad640(u32, W*, void*, u32); int fn_0004ff0c(WW*, void*, int);
extern "C" static void __attribute__((noinline)) stub_006fe86c(S* p0, W* p1, u32 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } extern "C" static void __attribute__((noinline)) stub_006fde58(S* p0, W* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" int fn_006ff084(S* s, int a1, W* w, void* a3) { int t7; LT v1; LT v25; if (w != 0) { void* v = w->v; WW* d = (WW*)w; stub_006fe86c(s, w, (u32)(a3)); stub_006fde58(s, w); if (s->a2128 == 1) { fn_006ad640((u32)(s->a1736), w, v, (u32)(189)); fn_006ad640((u32)(s->a1736), w, v, (u32)((s->a2064))); fn_006ad640((u32)(s->a1736), w, v, (u32)(46)); for (v1 = (int)(0); v1 < 3; v1++) { fn_006ad640((u32)(s->a1736), w, v, (u32)((s->a2052 + v1))); } for (v25 = (int)(0); v25 < 3; v25++) { fn_006ad640((u32)(s->a1736), w, v, (u32)((s->a2060 + v25))); } s->a2128 = (u32)(2); return 2; } if (s->a2128 != 2) { if (s->a2128 != 3) { return 2; } s->a2128 = (u32)(1); return (s->a1736->f_397c != 0 ? 1 : 3); } t7 = (int)(fn_0004ff0c(d, v, 189)); if ((t7 & 0xff) != 0) { return 2; } s->a2128 = (u32)(3); return 2; } return 2; }
}
