#include "wkc2.h"
struct WW; typedef int LT; 
#define IX(i) i
struct W { char z[404]; void* v; }; struct S;  struct S { char z0[128]; u32 a128; char z132[29]; bool a161; char z162[142]; u8 a304; };
 
extern "C" {
void fn_0004dfc8(WW*, void*, u32, int, bool); u32 fn_00048e64(WW*, int, u32);
static void __attribute__((noinline)) stub_007c0684(S* p0, W* p1, u32 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } static void __attribute__((noinline)) stub_007c0770(S* p0, W* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" int fn_007c16cc(S* s, int a1, int a2, W* w, void* a4) { WW* d = (WW*)w; LT v1; void* v = w->v; if (s->a161 != 0) { if (s->a304 == 0) { return 1; } fn_0004dfc8(d, v, (u32)(s->a128), 1, 0); for (v1 = (0); v1 < 5; v1++) { fn_0004dfc8(d, v, (u32)(fn_00048e64(d, 297, 150) + IX(v1)), 1, 0); } stub_007c0684(s, w, (u32)(a4)); stub_007c0770(s, w); return 1; } return 1;}
}
